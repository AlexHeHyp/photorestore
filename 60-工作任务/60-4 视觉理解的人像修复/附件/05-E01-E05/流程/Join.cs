using System;
using System.IO;
using System.Drawing;
using System.Drawing.Imaging;
using System.Drawing.Drawing2D;
using System.Runtime.InteropServices;
using System.Collections.Generic;
class Join {
 static int[] left={0,480,236,1940,4,507,266}, top={0,750,126,224,0,269,280};
 static int Byte(double x){return Math.Min(255,Math.Max(0,(int)Math.Round(x)));}
 static Bitmap Scale(Bitmap b,int w,int h){
 var n=new Bitmap(w,h,PixelFormat.Format24bppRgb);
 using(var g=Graphics.FromImage(n))using(var attr=new ImageAttributes()){
 attr.SetWrapMode(WrapMode.TileFlipXY);g.InterpolationMode=InterpolationMode.HighQualityBicubic;
 g.PixelOffsetMode=PixelOffsetMode.HighQuality;
 g.DrawImage(b,new Rectangle(0,0,w,h),0,0,b.Width,b.Height,GraphicsUnit.Pixel,attr);}
 return n;}
 static Bitmap Read(string fn){using(Bitmap b=new Bitmap(fn))return b.Clone(new Rectangle(0,0,b.Width,b.Height),PixelFormat.Format24bppRgb);}
 static void Align(Bitmap b,Bitmap t,Bitmap m){
 int w=b.Width;int h=b.Height;
 double[] a=new double[w*h],c=new double[w*h];
 var bb=Data(b);var tt=Data(t);var mm=Data(m);
 for(int j=0;j<a.Length;j++){a[j]=(bb[3*j]+2*bb[3*j+1]+bb[3*j+2])*0.25;c[j]=(tt[3*j]+2*tt[3*j+1]+tt[3*j+2])*0.25;}
 double best=-1;int bx=0,by=0;
 for(int pass=0;pass<2;pass++){
 int step=pass==0?4:1,range=pass==0?80:4,ox=bx,oy=by;
 for(int dy=oy-range;dy<=oy+range;dy+=step)for(int dx=ox-range;dx<=ox+range;dx+=step){
 double u=0,v=0,uu=0,vv=0,uv=0,n=0;for(int y=470;y<750;y+=4)for(int x=418;x<724;x+=4){
 int j=y*w+x;if(mm[3*j]<200)continue;double f=a[j+dy*w+dx],g=c[j];u+=f;v+=g;uu+=f*f;vv+=g*g;uv+=f*g;n++;}
 double r=(uv-u*v/n)/Math.Sqrt((uu-u*u/n)*(vv-v*v/n));if(r>best){best=r;bx=dx;by=dy;}
 }}
 Console.WriteLine("source dx/dy "+bx+" "+by+" corr "+best.ToString("F3"));
 using(var cp=b.Clone(new Rectangle(0,0,w,h),PixelFormat.Format24bppRgb))
 using(var g=Graphics.FromImage(b))g.DrawImageUnscaled(cp,-bx,-by);
 }
 static void Paste(int i,string ver,Bitmap output,byte[] region){
 string sub=i==6?"2":"";
 using(Bitmap t=Read("T"+sub+".png"))
 using(Bitmap m=Read("M"+sub+".png"))
 using(Bitmap raw=Read("raw-"+ver+".png"))
 using(Bitmap b=Scale(raw,t.Width,t.Height)){
 if(i==3)Align(b,t,m);
 double[] shift=new double[3];double n=0;
 for(int y=0;y<m.Height;y++)for(int x=0;x<m.Width;x++){
 double a=m.GetPixel(x,y).R/255.0;if(a<=0)continue;
 Color s=t.GetPixel(x,y),v=b.GetPixel(x,y);n+=a;shift[0]+=a*(s.R-v.R);shift[1]+=a*(s.G-v.G);shift[2]+=a*(s.B-v.B);}
 for(int k=0;k<3;k++)shift[k]=i==1?0:Math.Max(-14,Math.Min(14,shift[k]/n));
 for(int y=0;y<m.Height;y++)for(int x=0;x<m.Width;x++){
 int u=left[i]+x,v=top[i]+y;double a=m.GetPixel(x,y).R/255.0;if(a<=0)continue;
 if(i!=1)a*=0.86;
 int idx=v*output.Width+u;if(region[idx]!=0)throw new Exception("overlap");region[idx]=(byte)i;
 Color s=t.GetPixel(x,y),c=b.GetPixel(x,y);
 output.SetPixel(u,v,Color.FromArgb(Byte(s.R+a*(c.R+shift[0]-s.R)),Byte(s.G+a*(c.G+shift[1]-s.G)),Byte(s.B+a*(c.B+shift[2]-s.B))));
 }
 Console.WriteLine("raw "+i+ver+" "+raw.Width+"x"+raw.Height+" RGB correction "+string.Format("{0:F1}/{1:F1}/{2:F1}",shift[0],shift[1],shift[2]));
 }}
 static byte[] Data(Bitmap b){
 var d=b.LockBits(new Rectangle(0,0,b.Width,b.Height),ImageLockMode.ReadOnly,PixelFormat.Format24bppRgb);
 byte[] r=new byte[b.Width*b.Height*3];
 for(int y=0;y<b.Height;y++)Marshal.Copy(IntPtr.Add(d.Scan0,d.Stride*y),r,y*b.Width*3,b.Width*3);
 b.UnlockBits(d);return r;}
 static bool Diff(byte[] a,byte[] b,int idx){int j=idx*3;return a[j]!=b[j]||a[j+1]!=b[j+1]||a[j+2]!=b[j+2];}
 static void Main(string[] args){
 for(int i=1;i<=5;i++){string dir=Path.Combine(args[0],"E0"+i);Directory.SetCurrentDirectory(dir);
 using(Bitmap o=Read(Directory.GetFiles(dir,"O*.jpg")[0]))using(Bitmap s=Read("S.png")){
 var ori=Data(o);var baseData=Data(s);int width=s.Width,height=s.Height;int n=width*height;
 int basechg=0,sub=0;for(int j=0;j<n;j++){if(Diff(ori,baseData,j)){basechg++;if(i==4&&j%width>=360&&j/width>=267)sub++;}}
 Console.WriteLine("E0"+i+" width "+width+" height "+height+" S-O "+basechg+" inset "+sub);
 List<byte[]> earlier=new List<byte[]>();
 foreach(string ver in new string[]{"A","B","C"}){
 if(!File.Exists("raw-"+ver+".png"))continue;
 byte[] reg=new byte[n];
 using(Bitmap output=Read("S.png")){
 Paste(i,ver,output,reg);if(i==5)Paste(6,"A2",output,reg);output.Save(ver+".png",ImageFormat.Png);}
 using(Bitmap b=Read(ver+".png")){
 var result=Data(b);int count=0,outside=0,inset=0,p2=0,approved=0;double mae=0;
 int[] changes=new int[earlier.Count],leak=new int[earlier.Count];
 for(int j=0;j<n;j++){
 if(reg[j]!=0){approved++;for(int c=0;c<3;c++)mae+=Math.Abs(baseData[j*3+c]-result[j*3+c]);}
 if(Diff(baseData,result,j)){count++;if(reg[j]==0)outside++;if(reg[j]==6)p2++;}
 if(i==4&&j%width>=360&&j/width>=267&&Diff(ori,result,j))inset++;
 for(int k=0;k<earlier.Count;k++)if(Diff(result,earlier[k],j)){changes[k]++;if(reg[j]!=i)leak[k]++;}
 }
 Console.WriteLine("QA "+i+ver+" allowed "+approved+" changed "+count+" outside "+outside+" inset "+inset+" P2 "+p2+" MAE "+(mae/(3*approved)).ToString("F2"));
 for(int k=0;k<changes.Length;k++)Console.WriteLine("vs "+"AB"[k]+" changed "+changes[k]+" outside P1 "+leak[k]);
 if(i==5)earlier.Add(result);
 if(outside>0||inset>0)throw new Exception("QA failure");
 }
 }
 }
 }
 }
}
