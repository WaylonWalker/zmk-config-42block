// Thin driver uses the committed native-gallery renderer unchanged.
// Only rigid display pose transforms; never modify exported CAD/STL files.
#define main existing_native_gallery_main
#include "raster.cpp"
#undef main
#include <stdexcept>
int main(int argc,char**argv){
  if(argc<15 || (argc-8)%7!=0){std::cerr<<"usage: catalog-render output-prefix normalXYZ upXYZ file tXYZ rXYZ [file tXYZ rXYZ ...]\n";return 2;}
  try{
    std::string prefix=argv[1];V normal={std::stod(argv[2]),std::stod(argv[3]),std::stod(argv[4])},up={std::stod(argv[5]),std::stod(argv[6]),std::stod(argv[7])};
    std::vector<Tri> all;
    for(int i=8;i<argc;i+=7){
      V t={std::stod(argv[i+1]),std::stod(argv[i+2]),std::stod(argv[i+3])};
      V r={std::stod(argv[i+4]),std::stod(argv[i+5]),std::stod(argv[i+6])};r=r*(acos(-1)/180.);
      auto tris=read(argv[i],(i==8?V{109,199,204}:V{222,170,91}));
      for(auto &tri:tris) for(auto &p:tri.p){
        V q={p.x,p.y*cos(r.x)-p.z*sin(r.x),p.y*sin(r.x)+p.z*cos(r.x)};
        p={q.x*cos(r.y)+q.z*sin(r.y),q.y,-q.x*sin(r.y)+q.z*cos(r.y)};
        q={p.x*cos(r.z)-p.y*sin(r.z),p.x*sin(r.z)+p.y*cos(r.z),p.z};p=q+t;
      }
      all.insert(all.end(),tris.begin(),tris.end());
    }
    if(all.empty())throw std::runtime_error("no native triangles");
    render(all,{.5,-.8,1},{0,0,1},prefix+"-iso.ppm",1600,950);
    render(all,normal,up,prefix+"-label.ppm",1600,950);
    render(all,{0,0,-1},{0,1,0},prefix+"-underside.ppm",1600,950);
  }catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}
}
