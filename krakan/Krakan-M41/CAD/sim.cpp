// Dynamics experiment only. No driver, robot interface or firmware.
#include <cmath>
#include <algorithm>
#include <vector>
#include <array>
using namespace std;
using S=array<double,4>;
S add(S s,S a,double h){for(int i=0;i<4;i++)s[i]+=a[i]*h;return s;}
extern "C" int experiment(const double *p,double *out,int count){
 const double M=p[0], L=p[1], B=p[2], J=p[3], base=p[4],tx=p[5],tz=p[6],A=p[7],D=p[8],C=p[9];
 const double n=p[14],stall=p[15],noLoad=p[16],volts=p[17],lim=p[18],rr=p[19],dt=p[20],release=p[21],w0=p[22];
 const int every=lround(p[23]/dt), ticks=lround(p[24]/dt),span=lround(p[25]/dt);
 const double quant=p[26],kt=stall/4.75,ke=11.4/(noLoad*M_PI/30),r=.05,g=9.81,dc=.2,res=2.8;
 const double bias=p[27],feed=p[28],offset=p[29],eff=p[30];
 S s={0,release,0,w0};vector<S> obs(count);
 double target=0,current=0,voltage=0,mu=0,normal=0,rpm=0,tau=0,raw=0,tail=0,work=0,rate=0;
 auto step=[&](S u)->S{
  auto [x,phi,v,w]=u;
  double st=sin(phi),ct=cos(phi),k=L*ct+D,det=A*C-k*k;
  double omg=v/r-w;
  rpm=omg*30/M_PI;
  double drag=.25*tanh(omg/.85);
  double ask=target/(eff*kt)+drag;
  double i=clamp(ask,-lim,lim);
  double V=clamp(i*res+ke*omg,-volts+dc,volts-dc);
  current=(V-ke*omg)/res;
  voltage=V;
  tau=eff*kt*(current-drag);
  double roll=rr*M*g*tanh(v/.015);
  double f=2*tau/r-roll+L*st*w*w;
  double h=L*g*st-2*tau;
  double acc=(C*f-k*h)/det, alpha=(A*h-k*f)/det;
  normal=M*g-L*(ct*w*w+st*alpha);
  mu=abs(M*acc+L*(ct*alpha-st*w*w))/max(.0001,normal);
  tail=r-.007+tz*cos(base+phi)-tx*sin(base+phi);
  rate=2*tau*omg-roll*v;
  return {v,w,acc,alpha};
 };
 for(int j=0;j<count;j++){
  const auto [x,a,v,w]=s;
  double phi=a+bias;
  double encoder=x/r-(a-release)+offset;
  if(quant>0){double q=quant*2*M_PI/(48*n);encoder=round(encoder/q)*q;}
  double xx=r*(encoder-offset+a-release);
  double vv=j>=span?(xx-obs[j-span][0])/(span*dt):0.;
  obs[j]={xx,phi,vv,w};
  if(j%every==0 && j>=ticks){
   auto state=obs[j-ticks];target=0;
   for(int i=0;i<4;i++)target+=p[10+i]*state[i];
   target+=feed*tanh(state[2]/.025);
  }
  S k1=step(s);double power1=rate;
  double E=.5*A*v*v+.5*C*w*w+(D+L*cos(a))*v*w+L*g*(cos(a)-1);
  double *row=out+j*18;
  double values[18]={j*dt,x,a,v,w,k1[2],k1[3],current,voltage,tau,rpm,mu,normal,tail,E,work,target,vv};
  copy(values,values+18,row);
  if(abs(a)>.52||tail<0||normal<=0||abs(current)>lim+.0001)return j+1;
  S k2=step(add(s,k1,.5*dt));double power2=rate;
  S k3=step(add(s,k2,.5*dt));double power3=rate;
  S k4=step(add(s,k3,dt));double power4=rate;
  work+=dt*(power1+2*power2+2*power3+power4)/6;
  for(int i=0;i<4;i++)s[i]+=dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6;
 }
 return count;
}
