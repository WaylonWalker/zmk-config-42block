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
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){auto i=(size_t(y)*W+x)*3;double g=1.0-y/double(H);img[i]=uint8_t(19+7*g);img[i+1]=uint8_t(32+8*g);img[i+2]=uint8_t(44+9*g);}
 for(const auto& tr:t){V n=cross(tr.p[1]-tr.p[0],tr.p[2]-tr.p[0]);if(norm(n)<1e-12)continue;n=unit(n);
 // Raw closed mesh, shade front/back based on visible normal; depth determines visibility.
 if(dot(n,d)<0)n=n*(-1);
 double shade=.30+.62*std::max(0.0,dot(n,light))+.12*std::max(0.0,dot(n,d));P p[3];for(int j=0;j<3;j++)p[j]={(dot(tr.p[j],u)-cx)*scl+W/2.,H/2.-(dot(tr.p[j],v)-cy)*scl,dot(tr.p[j],d)};
 double den=(p[1].y-p[2].y)*(p[0].x-p[2].x)+(p[2].x-p[1].x)*(p[0].y-p[2].y);if(std::abs(den)<1e-10)continue;
 int xa=std::max(0,(int)floor(std::min({p[0].x,p[1].x,p[2].x}))),xb=std::min(W-1,(int)ceil(std::max({p[0].x,p[1].x,p[2].x}))),ya=std::max(0,(int)floor(std::min({p[0].y,p[1].y,p[2].y}))),yb=std::min(H-1,(int)ceil(std::max({p[0].y,p[1].y,p[2].y})));
 for(int y=ya;y<=yb;y++)for(int x=xa;x<=xb;x++){double X=x+.5,Y=y+.5,a=((p[1].y-p[2].y)*(X-p[2].x)+(p[2].x-p[1].x)*(Y-p[2].y))/den,b=((p[2].y-p[0].y)*(X-p[2].x)+(p[0].x-p[2].x)*(Y-p[2].y))/den,c=1-a-b;if(a< -1e-8||b< -1e-8||c< -1e-8)continue;double z=a*p[0].z+b*p[1].z+c*p[2].z;size_t i=size_t(y)*W+x;if(z<=dep[i])continue;dep[i]=float(z);double depthShade=(std::abs(d.z)<.90?.78:.40)+(std::abs(d.z)<.90?.22:.60)*std::exp(-std::max(0.,nearDepth-z)/6.0);img[i*3]=uint8_t(std::clamp(shade*depthShade*tr.col.x,0.,255.));img[i*3+1]=uint8_t(std::clamp(shade*depthShade*tr.col.y,0.,255.));img[i*3+2]=uint8_t(std::clamp(shade*depthShade*tr.col.z,0.,255.));}
 }
 std::ofstream f(out,std::ios::binary);f<<"P6\n"<<W<<" "<<H<<"\n255\n";f.write((char*)img.data(),img.size());std::cout<<"Rendered "<<t.size()<<" unmodified STL triangles to "<<out<<"\n";
}
int main(int argc,char**argv){
 if(argc<2){std::cerr<<"usage raster left.stl right.stl [center.stl] [installed-feature.stl ...]\n";return 1;}
 auto l=read(argv[1],{109,199,204});
 if(argc>=3){auto r=read(argv[2],{242,188,92});l.insert(l.end(),r.begin(),r.end());}
 if(argc>=4){auto c=read(argv[3],{222,170,91});l.insert(l.end(),c.begin(),c.end());}
 for(int i=4;i<argc;i++){auto f=read(argv[i],{222,170,91});l.insert(l.end(),f.begin(),f.end());}
 render(l,{0,0,1},{0,1,0},"proof-top.ppm",1600,850);
 render(l,{0,0,-1},{0,1,0},"proof-bottom.ppm",1600,850);
 render(l,{0,-1,0},{0,0,1},"proof-front.ppm",1200,600);
 render(l,{.5,-.8,1.0},{0,0,1},"proof-iso.ppm",1600,950);
}

