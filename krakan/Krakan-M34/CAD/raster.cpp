#include <cmath>
#include <algorithm>
extern "C" void draw(unsigned char *p, int N, const float *v, const int *f,int n){
for(int k=0;k<n;k++,f+=3){
 const float *a=v+2*f[0], *b=v+2*f[1], *c=v+2*f[2];
 int lo=std::max(0,(int)std::floor(std::min({a[0],b[0],c[0]}))), hi=std::min(N-1,(int)std::ceil(std::max({a[0],b[0],c[0]})));
 int z0=std::max(0,(int)std::floor(std::min({a[1],b[1],c[1]}))), z1=std::min(N-1,(int)std::ceil(std::max({a[1],b[1],c[1]})));
 float x1=b[0]-a[0],x2=c[0]-a[0],y1=b[1]-a[1],y2=c[1]-a[1],D=x1*y2-x2*y1;
 if(std::abs(D)<1e-8)continue;
 for(int y=z0;y<=z1;y++)for(int x=lo;x<=hi;x++){
  float u=((x-a[0])*y2-(y-a[1])*x2)/D,w=((y-a[1])*x1-(x-a[0])*y1)/D;
  if(u>=0 && w>=0 && u+w<=1)p[N*y+x]=255;
 }
}}
