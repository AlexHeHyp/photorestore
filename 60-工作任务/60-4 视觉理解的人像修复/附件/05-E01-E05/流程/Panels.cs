using System;
using System.IO;
using System.Drawing;
using System.Drawing.Imaging;
using System.Drawing.Drawing2D;
using System.Drawing.Text;
class Panels {
 static string FileName(string v){return v=="O"||v=="R"?Directory.GetFiles(".",v+"*.jpg")[0]:v+".png";}
 static void Board(string name,string list,string titles,int cols,int w,int h,int x,int y,int cw,int ch){
 string[] files=list.Split(' '),labels=titles.Split('|');int rows=(files.Length+cols-1)/cols;
 int gap=12,bar=44;
 using(var b=new Bitmap(cols*(w+gap)+gap,rows*(h+gap+bar)+gap,PixelFormat.Format24bppRgb))
 using(var g=Graphics.FromImage(b))
 using(var font=new Font("Microsoft YaHei",19,FontStyle.Bold,GraphicsUnit.Pixel))
 using(var ink=new SolidBrush(Color.FromArgb(238,245,247)))
 using(var panel=new SolidBrush(Color.FromArgb(30,50,65))){
 g.Clear(Color.FromArgb(236,240,241));g.TextRenderingHint=TextRenderingHint.AntiAliasGridFit;g.InterpolationMode=InterpolationMode.HighQualityBicubic;g.PixelOffsetMode=PixelOffsetMode.HighQuality;
 for(int i=0;i<files.Length;i++){
 int l=gap+i%cols*(w+gap),t=gap+i/cols*(h+gap+bar);
 g.FillRectangle(panel,l,t,w,bar);g.DrawString(labels[i],font,ink,l+13,t+8);
 using(var pic=new Bitmap(FileName(files[i]))){
 int pw=cw==0?pic.Width:cw,ph=ch==0?pic.Height:ch;double r=Math.Min((double)w/pw,(double)h/ph);
 int rw=(int)Math.Round(pw*r),rh=(int)Math.Round(ph*r);
 g.DrawImage(pic,new Rectangle(l+(w-rw)/2,t+bar+(h-rh)/2,rw,rh),x,y,pw,ph,GraphicsUnit.Pixel);}
 }
 b.Save(name+".png",ImageFormat.Png);
 }}
 static void Main(string[] args){
 string[] versions={"","O A A-match","O S A","S A B C","S A B C","O A-P1 B-P1 C-P1"};
 string[] labels={"","O   原图|A   白痕回贴|A+   接缝校色","O   原图|S   仅减轻底部泛白|A   去雾后局部修脸","S   基础降噪|A   单图修复|B   加参考照|C   加参考照和部位限制","S   主窗提亮降噪|A   单图修复|B   加参考照|C   加参考照和部位限制","O   原图|A   单图修复|B   加参考照|C   加参考照和部位限制"};
 string[] order1={"","A O","A S","C S B A","B C A S","C-P1 B-P1 A-P1"};
 string[] order2={"","O A","S A","B A C S","S A C B","B-P1 A-P1 C-P1"};
 for(int i=1;i<=5;i++){
 Directory.SetCurrentDirectory(Path.Combine(args[0],"E0"+i));
 int x=0,y=0,cw=0,ch=0,w=0,h=0,cols=2;
 if(i==1){x=480;y=750;cw=ch=544;w=h=430;cols=3;}
 if(i==2){cw=290;ch=200;x=253;y=137;w=435;h=300;cols=3;}
 if(i==3){x=2232;y=487;cw=ch=600;w=h=600;}
 if(i==4){w=484;h=362;}
 if(i==5){x=490;y=263;cw=102;ch=76;w=408;h=304;}
 Board("compare",versions[i],labels[i],cols,w,h,x,y,cw,ch);
 if(i==1)Board("scene","O A-match","O   原图|A+   局部修复及接缝校色",2,440,556,0,0,0,0);
 if(i==2)Board("scene","O S","O   原图|S   基础去雾",2,600,450,0,0,0,0);
 if(i==3)Board("scene","O R","O   目标 115|R   同人参考 113",2,600,450,0,0,0,0);
 if(i==4)Board("scene","O R","O   目标 119|R   同人参考 120",2,484,362,0,0,0,0);
 if(i==5){
 Board("scene","O R","O   目标 065|R   只给棕色外套人物的参考 064",2,600,450,0,0,0,0);
 Board("control","O A","P2   原图|P2   已撤回的单图结果",2,400,300,241,264,100,75);
 }
 if(i>=3)Board("input","T ref","图 1   实际编辑输入|图 2   实际参考裁片",2,360,360,0,0,0,0);
 if(i>=2){
 for(int z=1;z<=2;z++){
 string order=(z==1?order1:order2)[i];
 string nums=i==2?"01|02":i==5?"01|02|03":"01|02|03|04";
 int nc=i==5?3:2;
 if(i==4)Board("blind"+z,order,nums,nc,528,600,119,4,264,300);else Board("blind"+z,order,nums,nc,w,h,x,y,cw,ch);
 int fw=i==4?484:i==5?640:800,fh=i==4?362:i==5?480:600;
 Board("full"+z,order,nums,nc,fw,fh,0,0,0,0);
 }
 }
 }
 }
}
