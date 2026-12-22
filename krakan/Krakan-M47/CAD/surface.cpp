#include <algorithm>
#include <cmath>
#include <vector>
extern "C" void draw(const float* pts,int n,int w,int h,float scale,float cx,float cy,float *zmap,float *lum){
 for(int i=0;i<n;i++){
  const float *p=pts+9*i;
  float x=cx+scale*p[0],y=cy-scale*p[1],z=p[2];
  float a=scale*(p[3]-p[0]),b=scale*(p[1]-p[4]),c=p[5]-z;
  float d=scale*(p[6]-p[0]),e=scale*(p[1]-p[7]),f=p[8]-z;
  float D=a*e-b*d;
  if(fabs(D)<1e-8f)continue;
  float nx=scale*(b*f-c*e),ny=scale*(c*d-a*f),nz=D;
  float L=sqrt(nx*nx+ny*ny+nz*nz);
  float grey=.29f+.71f*std::max(0.f,(-.34f*nx-.73f*ny+.59f*nz)*(D<0?-1.f:1.f)/L);
  const int x0=std::max(0,(int)ceil(x+std::min({0.f,a,d}))),x1=std::min(w-1,(int)floor(x+std::max({0.f,a,d})));
  const int y0=std::max(0,(int)ceil(y+std::min({0.f,b,e}))),y1=std::min(h-1,(int)floor(y+std::max({0.f,b,e})));
  for(int j=y0;j<=y1;j++)for(int k=x0;k<=x1;k++){
   float s=((k-x)*e-(j-y)*d)/D,t=((j-y)*a-(k-x)*b)/D;
   if(s<-.00001f||t<-.00001f||s+t>1.00001f)continue;
   float Z=z+c*s+f*t;
   if(Z>zmap[j*w+k]){zmap[j*w+k]=Z;lum[j*w+k]=grey;}
  }
 }
}
