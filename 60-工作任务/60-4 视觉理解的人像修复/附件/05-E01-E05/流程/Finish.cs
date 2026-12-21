using System;
using System.IO;
using System.Drawing;
using System.Drawing.Imaging;
class Finish {
 static int Clip(double x){return Math.Max(0,Math.Min(255,(int)Math.Round(x)));}
 static int Clamp(int x){return Math.Max(0,Math.Min(543,x));}
 static int[] line={121,120,162,151,192,169,232,203,270,244,317,293,355,334,386,368,410,401,450,446,483,482,527,526,545,540};
 static double Y(Color c){return 0.299*c.R+0.587*c.G+0.114*c.B;}
 static void Measure(Bitmap b,string name){
 double l=0,refL=0;int n=0;
 for(int x=215;x<416;x++){int k=2;while(line[k]<x)k+=2;
 int y=(int)Math.Round(line[k-1]+(x-line[k-2])*(line[k+1]-line[k-1])/(double)(line[k]-line[k-2]));
 for(int j=-3;j<=3;j++){
 l+=Y(b.GetPixel(480+x,750+y+j));
 refL+=0.5*(Y(b.GetPixel(480+x-15,750+y+j+15))+Y(b.GetPixel(480+x+15,750+y+j-15)));n++;}}
 Console.WriteLine(name+" mean line "+(l/n).ToString("F2")+" sides "+(refL/n).ToString("F2")+" signed delta "+((l-refL)/n).ToString("F2"));
 }
 static void Main(string[] args){
 Directory.SetCurrentDirectory(Path.Combine(args[0],"E01"));
 using(var s=new Bitmap("S.png")) using(var m=new Bitmap("M.png"))using(var a=new Bitmap("A.png"))using(var outp=new Bitmap("A.png")){
 Measure(s,"O");Measure(a,"A");
 double[,,] diff=new double[544,544,3];
 for(int y=0;y<544;y++)for(int x=0;x<544;x++){
 if(m.GetPixel(x,y).R==0)continue;
 Color raw=a.GetPixel(480+x,750+y);
 double n=0;double[] delta=new double[3];
 for(int side=-1;side<=1;side+=2)for(int q=-13;q<=13;q+=2)for(int r=14;r<=20;r+=2){
 int u=Clamp(x+q+side*r),v=Clamp(y+q-side*r);if(m.GetPixel(u,v).R>0)continue;
 Color orig=s.GetPixel(480+u,750+v);
 int f=Clamp(x+q),g=Clamp(y+q);
 Color z=a.GetPixel(480+f,750+g);
 double weight=1.0/(1+Math.Pow((Y(orig)-Y(raw))/32.0,2));
 n+=weight;delta[0]+=(orig.R-z.R)*weight;delta[1]+=(orig.G-z.G)*weight;delta[2]+=(orig.B-z.B)*weight;
 }
 if(n>0)for(int k=0;k<3;k++)diff[x,y,k]=Math.Max(-20,Math.Min(20,delta[k]/n));
 }
 for(int y=0;y<544;y++)for(int x=0;x<544;x++){
 double alpha=m.GetPixel(x,y).R/255.0;if(alpha==0)continue;
 double[] d=new double[3];double n=0;
 for(int q=-4;q<=4;q++)for(int r=-4;r<=4;r++){
 int u=Clamp(x+q),v=Clamp(y+r);if(m.GetPixel(u,v).R==0)continue;n++;
 for(int k=0;k<3;k++)d[k]+=diff[u,v,k];}
 var c=a.GetPixel(480+x,750+y);
 outp.SetPixel(480+x,750+y,Color.FromArgb(Clip(c.R+alpha*d[0]/n),Clip(c.G+alpha*d[1]/n),Clip(c.B+alpha*d[2]/n)));
 }
 outp.Save("A-match.png",ImageFormat.Png);
 using(var res=new Bitmap("A-match.png")){
 Measure(res,"A-match");int ch=0,leak=0;
 for(int y=0;y<s.Height;y++)for(int x=0;x<s.Width;x++)if(s.GetPixel(x,y)!=res.GetPixel(x,y)){ch++;if(x<480||y<750||m.GetPixel(x-480,y-750).R==0)leak++;}
 Console.WriteLine("E01 matched changed "+ch+" outside "+leak);}
 }
 Directory.SetCurrentDirectory(Path.Combine(args[0],"E05"));
 using(var s=new Bitmap("S.png"))using(var m=new Bitmap("M.png")){
 foreach(string v in new string[]{"A","B","C"}){
 using(var pic=new Bitmap(v+".png")){
 for(int y=280;y<332;y++)for(int x=266;x<318;x++)pic.SetPixel(x,y,s.GetPixel(x,y));
 pic.Save(v+"-P1.png",ImageFormat.Png);}
 using(var res=new Bitmap(v+"-P1.png"))using(var before=new Bitmap(v+".png")){
 int ch=0,bad=0,d=0;
 for(int y=0;y<s.Height;y++)for(int x=0;x<s.Width;x++){
 if(res.GetPixel(x,y)!=s.GetPixel(x,y)){ch++;if(x<507||x>=573||y<269||y>=335||m.GetPixel(x-507,y-269).R==0)bad++;}
 else if(res.GetPixel(x,y)!=before.GetPixel(x,y))d++;}
 Console.WriteLine(v+"-P1 changed "+ch+" outside "+bad+" reverted "+d);}
 }}
 }
}
