using System;
using System.IO;
using System.Drawing;
using System.Drawing.Imaging;
class Masks{
 static double Smooth(double x){x=Math.Max(0,Math.Min(1,x));return x*x*(3-2*x);}
 static double Seg(double x,double y,double a,double b,double c,double d){
 double u=c-a,v=d-b,t=Math.Min(1,Math.Max(0,((x-a)*u+(y-b)*v)/(u*u+v*v)));
 return Math.Sqrt((x-a-t*u)*(x-a-t*u)+(y-b-t*v)*(y-b-t*v));}
 static int[] line={121,120,162,151,192,169,232,203,270,244,317,293,355,334,386,368,410,401,450,446,483,482,527,526,545,540};
 static int[] p3={391,499,427,457,468,455,519,473,560,469,598,490,625,508,683,506,727,536,744,578,717,652,675,700,613,770,556,792,488,768,429,724,403,675,393,604};
 static int[] p4={146,8,276,1,320,21,348,64,350,214,317,278,275,303,231,288,199,254,178,218,153,201,148,157,156,122,162,103,163,83,148,68};
 static double Poly(int x,int y,int[] p,double edge){
 bool inside=false;double d=1e8;
 for(int i=0,j=p.Length-2;i<p.Length;j=i,i+=2){
 double ax=p[j],ay=p[j+1],bx=p[i],by=p[i+1];
 if((ay>y)!=(by>y) && x<(bx-ax)*(y-ay)/(by-ay)+ax)inside=!inside;
 d=Math.Min(d,Seg(x,y,ax,ay,bx,by));}
 return inside?Smooth(d/edge):0;}
 static double Oval(int x,int y,double cx,double cy,double rx,double ry,double softness){
 double a=(x-cx)/rx,b=(y-cy)/ry;return Smooth((1-Math.Sqrt(a*a+b*b))/softness);}
 static double Alpha(int i,int x,int y){
 if(i==1){double d=1e8;for(int j=2;j<line.Length;j+=2)d=Math.Min(d,Seg(x,y,line[j-2],line[j-1],line[j],line[j+1]));return Smooth((17-d)/8.0);}
 if(i==2)return Math.Max(Oval(x,y,101.5,109,29,40,0.32),Oval(x,y,228,88,28,35,0.35));
 if(i==3)return Poly(x,y,p3,57);
 if(i==4)return Poly(x,y,p4,21);
 if(i==5)return Oval(x,y,32.7,33.8,14.9,16.3,0.37);
 return Oval(x,y,25,23,14.0,15.4,0.35);}
 static void Main(string[] args){
 for(int i=1;i<=6;i++){string dir=Path.Combine(args[0],"E0"+Math.Min(i,5));Directory.SetCurrentDirectory(dir);
 using(Bitmap t=new Bitmap(i==6?"T2.png":"T.png"))
 using(Bitmap m=new Bitmap(t.Width,t.Height,PixelFormat.Format24bppRgb)){
 int count=0;
 for(int y=0;y<t.Height;y++)for(int x=0;x<t.Width;x++){
 int a=(int)Math.Round(255*Alpha(i,x,y));m.SetPixel(x,y,Color.FromArgb(a,a,a));if(a!=0)count++;
 }
 m.Save(i==6?"M2.png":"M.png",ImageFormat.Png);Console.WriteLine(i+" "+count);}
 }} }
