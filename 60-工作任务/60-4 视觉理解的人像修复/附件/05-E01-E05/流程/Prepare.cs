using System;
using System.IO;
using System.Drawing;
using System.Drawing.Imaging;
class Prepare {
 static int B(double a) {return Math.Min(255,Math.Max(0,(int)Math.Round(a)));}
 static double Smooth(double x){x=Math.Max(0, Math.Min(1,x));return x*x*(3-2*x);}
 static void Cut(Bitmap b,string name,int x,int y,int w,int h){
 using(Bitmap c=b.Clone(new Rectangle(x,y,w,h),PixelFormat.Format24bppRgb)) c.Save(name+".png",ImageFormat.Png);}
 static void Main(string[] args){
 for(int i=1;i<=5;i++){string dir=Path.Combine(args[0],"E0"+i);Directory.SetCurrentDirectory(dir);
 using(Bitmap s=new Bitmap(Directory.GetFiles(dir,"O*.jpg")[0])){
 if(i==2 || i==4)for(int y=0;y<s.Height;y++)for(int x=0;x<s.Width;x++){
 Color c=s.GetPixel(x,y);double r=c.R,g=c.G,b=c.B;
 if(i==2){double v=0.295*Smooth((y-420)/177.0)*(1-Smooth((x-505)/39.0)*(1-Smooth((y-484)/32.0)));r=(r-255*v)/(1-v);g=(g-255*v)/(1-v);b=(b-255*v)/(1-v);}
 if(i==4){
 if(x<3||x>=481||y<2||y>=359||(x>=359&&y>=266))continue;
 double l=(r+g+b)/3.0;double lift=1+0.68*(1-l/255.0); r*=lift;g*=lift;b*=lift;
 }
 s.SetPixel(x,y,Color.FromArgb(B(r),B(g),B(b)));
 }
 if(i==3 || i==4){using(Bitmap c=s.Clone(new Rectangle(0,0,s.Width,s.Height),PixelFormat.Format24bppRgb)){
 for(int y=i==3?224:3;y<(i==3?1328:358);y++)for(int x=i==3?1940:4;x<(i==3?3044:480);x++){
 if(i==4&&x>=358&&y>=265)continue;
 Color u=c.GetPixel(x,y);double r=0,g=0,b=0,w=0;
 for(int j=-1;j<=1;j++)for(int k=-1;k<=1;k++){Color v=c.GetPixel(x+k,y+j);double diff=(Math.Abs(v.R-u.R)+Math.Abs(v.G-u.G)+Math.Abs(v.B-u.B))/3.0;double z=(k==0&&j==0)?12:1.0/(1+diff*diff/225);r+=z*v.R;g+=z*v.G;b+=z*v.B;w+=z;}
 s.SetPixel(x,y,Color.FromArgb(B(r/w),B(g/w),B(b/w)));
 }}
 }
 s.Save("S.png",ImageFormat.Png);
 if(i==1)Cut(s,"T",480,750,544,544);
 if(i==2)Cut(s,"T",236,126,330,220);
 if(i==3)Cut(s,"T",1940,224,1104,1104);
 if(i==4)Cut(s,"T",4,0,352,352);
 if(i==5){Cut(s,"T",507,269,66,66);Cut(s,"T2",266,280,52,52);}
 }
 if(i>=3)using(Bitmap r=new Bitmap(Directory.GetFiles(dir,"R*.jpg")[0])){
 if(i==3)Cut(r,"ref",1800,215,1280,1280);
 if(i==4)Cut(r,"ref",4,0,352,352);
 if(i==5)Cut(r,"ref",947,581,124,124);
 }
 Console.WriteLine(dir);
 }
 }
}
