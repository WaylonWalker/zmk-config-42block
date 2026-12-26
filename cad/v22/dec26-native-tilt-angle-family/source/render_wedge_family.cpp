// Orthographic diagnostic renderer. Reads binary STL triangles untouched;
// per-pixel depth buffer, no mesh alteration or repair.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <string>
#include <vector>
struct V{double x,y,z;V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};} V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};} V operator*(double s)const{return{x*s,y*s,z*s};}};
double dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
double norm(V a){return sqrt(dot(a,a));}V unit(V a){double n=norm(a);return n>1e-12?a*(1/n):V{0,0,1};}
struct Tri{V p[3];V col;};
std::vector<Tri> read(const std::string& path,V col){std::ifstream f(path,std::ios::binary);char hdr[80];f.read(hdr,80);uint32_t n;f.read((char*)&n,4);if(!f||n>10000000)throw std::runtime_error("invalid stl");std::vector<Tri> t(n);for(auto& a:t){float raw[12];uint16_t attr;f.read((char*)raw,48);f.read((char*)&attr,2);for(int j=0;j<3;j++)a.p[j]={raw[3+j*3],raw[4+j*3],raw[5+j*3]};a.col=col;}if(!f)throw std::runtime_error("truncated STL");return t;}
struct P{double x,y,z;}; 
void render(const std::vector<Tri>& t,V d,V up,const std::string& out,int W,int H){
 d=unit(d);V u=unit(cross(up,d)),v=cross(d,u),light=unit(d+u*.35+v*.65);
 double xmin=1e100,xmax=-xmin,ymin=xmin,ymax=-xmin,nearDepth=-1e100;for(auto& a:t)for(auto p:a.p){double x=dot(p,u),y=dot(p,v);xmin=std::min(xmin,x);xmax=std::max(xmax,x);ymin=std::min(ymin,y);ymax=std::max(ymax,y);nearDepth=std::max(nearDepth,dot(p,d));}
 double scl=std::min((W-70)/(xmax-xmin),(H-50)/(ymax-ymin)),cx=(xmin+xmax)/2,cy=(ymin+ymax)/2;
 std::vector<float> dep(size_t(W)*H,-std::numeric_limits<float>::infinity());std::vector<unsigned char> img(size_t(W)*H*3);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){auto i=(size_t(y)*W+x)*3;double g=1.0-y/double(H);img[i]=uint8_t(236+8*g);img[i+1]=uint8_t(240+7*g);img[i+2]=uint8_t(242+8*g);}
 for(const auto& tr:t){V n=cross(tr.p[1]-tr.p[0],tr.p[2]-tr.p[0]);if(norm(n)<1e-12)continue;n=unit(n);
 // Raw closed mesh, shade front/back based on visible normal; depth determines visibility.
 if(dot(n,d)<0)n=n*(-1);
 double shade=.30+.62*std::max(0.0,dot(n,light))+.12*std::max(0.0,dot(n,d));P p[3];for(int j=0;j<3;j++)p[j]={(dot(tr.p[j],u)-cx)*scl+W/2.,H/2.-(dot(tr.p[j],v)-cy)*scl,dot(tr.p[j],d)};
 double den=(p[1].y-p[2].y)*(p[0].x-p[2].x)+(p[2].x-p[1].x)*(p[0].y-p[2].y);if(std::abs(den)<1e-10)continue;
 int xa=std::max(0,(int)floor(std::min({p[0].x,p[1].x,p[2].x}))),xb=std::min(W-1,(int)ceil(std::max({p[0].x,p[1].x,p[2].x}))),ya=std::max(0,(int)floor(std::min({p[0].y,p[1].y,p[2].y}))),yb=std::min(H-1,(int)ceil(std::max({p[0].y,p[1].y,p[2].y})));
 for(int y=ya;y<=yb;y++)for(int x=xa;x<=xb;x++){double X=x+.5,Y=y+.5,a=((p[1].y-p[2].y)*(X-p[2].x)+(p[2].x-p[1].x)*(Y-p[2].y))/den,b=((p[2].y-p[0].y)*(X-p[2].x)+(p[0].x-p[2].x)*(Y-p[2].y))/den,c=1-a-b;if(a< -1e-8||b< -1e-8||c< -1e-8)continue;double z=a*p[0].z+b*p[1].z+c*p[2].z;size_t i=size_t(y)*W+x;if(z<=dep[i])continue;dep[i]=float(z);double depthShade=(std::abs(d.z)<.90?.84:.72)+(std::abs(d.z)<.90?.16:.28)*std::exp(-std::max(0.,nearDepth-z)/6.0);img[i*3]=uint8_t(std::clamp(shade*depthShade*tr.col.x,0.,255.));img[i*3+1]=uint8_t(std::clamp(shade*depthShade*tr.col.y,0.,255.));img[i*3+2]=uint8_t(std::clamp(shade*depthShade*tr.col.z,0.,255.));}
 }
 std::ofstream f(out,std::ios::binary);f<<"P6\n"<<W<<" "<<H<<"\n255\n";f.write((char*)img.data(),img.size());std::cout<<"Rendered "<<t.size()<<" unmodified STL triangles to "<<out<<"\n";
}

int main(int argc,char**argv){
 std::string dir=argv[1],model=argv[2],capfile=argv[3];
 bool small=model=="macro9-wireless";
 auto wedge=read(dir+"/wedge-replacement-cover.stl",{67,77,84});
 auto body=read(dir+"/body-1.stl",{85,125,132});
 auto door=read(dir+"/door-installed.stl",{129,159,161});
 std::vector<Tri> pieces=wedge;
 pieces.insert(pieces.end(),body.begin(),body.end());
 if(small){auto b=read(dir+"/body-2.stl",{82,121,128});pieces.insert(pieces.end(),b.begin(),b.end());}
 pieces.insert(pieces.end(),door.begin(),door.end());
 double angle=std::stod(argv[4])*3.141592653589793/180.,s=std::sin(angle),c=std::cos(angle),tz=(argc>5?std::stod(argv[5]):4.5)-((small?-42.:-91.)*s-2*c);
 auto cap=read(capfile,{206,222,221});
 std::vector<double> xs=small?std::vector<double>{-10,9,28}:std::vector<double>{-38,-19,0,19,38};
 std::vector<double> ys=small?std::vector<double>{-19,0,19}:std::vector<double>{-8,11,30};
 for(double x:xs)for(double y:ys)for(auto t:cap){
  for(auto &p:t.p){p.x+=x;p.y+=y;p.z+=small?28:17;double yy=p.y,zz=p.z;p.y=c*yy-s*zz;p.z=s*yy+c*zz+tz;}
  if(x==xs.back()&&y==ys.back())t.col={86,189,183};
  pieces.push_back(t);
 }
 render(pieces,{.72,-1.22,.84},{0,0,1},dir+"/hero.ppm",1500,1000);
 render(pieces,{1,0,.05},{0,0,1},dir+"/side.ppm",1150,850);
 render(pieces,{.65,1,-.05},{0,0,1},dir+"/rear.ppm",1150,850);
 render(pieces,{.32,-.22,-1.25},{0,1,0},dir+"/underside.ppm",1150,850);
 render(wedge,{.55,-.65,.9},{0,0,1},dir+"/cover-interface.ppm",1150,850);
}
