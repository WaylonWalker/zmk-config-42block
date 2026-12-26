// Independent per-pixel native triangle depth regression. No geometry repair,
// no face centroid painter order. Actual binary STL coordinates; same JS camera.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <vector>
#include <cstdint>
using namespace std;
struct V{double x,y,z;};
struct T{V v[3];};
struct I{int id;string path;V t;double yaw;};
struct Pose{double y,p;array<double,16> m;};
vector<T> mesh(const string& p){ifstream f(p,ios::binary);char h[80];f.read(h,80);uint32_t n;f.read((char*)&n,4);vector<T>a(n);for(auto&t:a){float q[12];uint16_t k;f.read((char*)q,48);f.read((char*)&k,2);for(int j=0;j<3;j++)t.v[j]={q[3+j*3],q[4+j*3],q[5+j*3]};}if(!f)throw runtime_error("invalid actual STL");return a;}
V mapv(const V&a,const I&i,const Pose&p,int w,int h){double r=i.yaw*M_PI/180,c=cos(r),s=sin(r);double x=a.x*c-a.y*s+i.t.x,y=a.x*s+a.y*c+i.t.y,z=a.z+i.t.z;auto&m=p.m;double X=m[0]*x+m[4]*y+m[8]*z+m[12],Y=m[1]*x+m[5]*y+m[9]*z+m[13],Z=m[2]*x+m[6]*y+m[10]*z+m[14],W=m[3]*x+m[7]*y+m[11]*z+m[15];return {(X/W+1)*w/2,(1-Y/W)*h/2,Z/W};}
double edge(const V&a,const V&b,double x,double y){return (x-a.x)*(b.y-a.y)-(y-a.y)*(b.x-a.x);}
int main(int argc,char**argv){ifstream f(argv[1]);int n;f>>n;vector<I>is(n);map<string,vector<T>>cache;int maxid=0;for(auto&i:is){f>>i.id>>i.path>>i.t.x>>i.t.y>>i.t.z>>i.yaw;maxid=max(maxid,i.id);if(!cache.count(i.path))cache[i.path]=mesh(i.path);}int count,w,h;f>>count>>w>>h;int all=0;double minpitch=100;cout<<"{\n\"cap_count\":"<<maxid<<",\"actual_instances\":"<<n<<",\"shared_assets\":"<<cache.size()<<",\"poses\":[";
 for(int pi=0;pi<count;pi++){Pose p;f>>p.y>>p.p;for(auto&x:p.m)f>>x;vector<int> last,first;vector<double>dep(w*h);for(int rev=0;rev<2;rev++){fill(dep.begin(),dep.end(),1e9);vector<int>id(w*h,-1);
  for(int j=0;j<n;j++){auto&i=is[rev?n-j-1:j];for(auto&t:cache[i.path]){V a=mapv(t.v[0],i,p,w,h),b=mapv(t.v[1],i,p,w,h),c=mapv(t.v[2],i,p,w,h);double ar=edge(a,b,c.x,c.y);if(abs(ar)<1e-10)continue;int x0=max(0,(int)floor(min({a.x,b.x,c.x}))),x1=min(w-1,(int)ceil(max({a.x,b.x,c.x}))),y0=max(0,(int)floor(min({a.y,b.y,c.y}))),y1=min(h-1,(int)ceil(max({a.y,b.y,c.y})));for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){double q=edge(b,c,x+.5,y+.5)/ar,r=edge(c,a,x+.5,y+.5)/ar,s=1-q-r;if(q<-1e-8||r<-1e-8||s<-1e-8)continue;double z=q*a.z+r*b.z+s*c.z;int k=y*w+x;if(z<dep[k]-1e-12||(abs(z-dep[k])<1e-12&&i.id<id[k])){dep[k]=z;id[k]=i.id;}}}}
  if(rev==0)first=id;else last=id;
 }
 vector<int>pixels(maxid+1);int diff=0;for(int k=0;k<w*h;k++){if(first[k]>0)pixels[first[k]]++;if(first[k]!=last[k])diff++;}int visible=0;for(int i=1;i<=maxid;i++)if(pixels[i]>0)visible++;if(visible==maxid)all++;if(pi)cout<<",";cout<<"{\n\"yaw\":"<<p.y<<",\"pitch\":"<<p.p<<",\"visible_caps\":"<<visible<<",\"actual_cap_pixels\":[";for(int i=1;i<=maxid;i++){if(i>1)cout<<",";cout<<pixels[i];}cout<<"],\"reversed_draw_order_pixel_difference\":"<<diff<<"}";if(diff)throw runtime_error("depth order changed native pixels");
 }cout<<"],\"poses_all_caps_visible\":"<<all<<",\"scope\":\"Independent CPU per-pixel native triangle depth audit; not WebGL/browser screenshot. Natural low-angle occlusion may occur.\"}\n";
}
