#define main unused_controller
#include "controller.cpp"
#undef main
using Action=array<double,3>;
// x and y control two separate paths along a log-regularization grid.
// third controls mixture. The agent can only see the three reward channels.
struct Actor {
 Net net{}; Vec feeling{},out{},trace{}; int pulses=0;
 void begin(){feeling={};trace={};}
 Action pulse(const Action& old,Vec noise,bool gamma){
  double phase=2*M_PI*(pulses%10)/10;
  double scale=gamma?1+.45*sin(phase):1;
  for(int j=0;j<3;j++){net.x[j]=feeling[j];net.x[3+j]=trace[j];}
  net.x[6]=1;
  for(int i=0;i<18;i++){
   double x=0;for(int j=0;j<7;j++)x+=net.x[j]*net.w[j*18+i];
   net.h[i]=tanh(x);
  }
  Vec next{};
  for(int j=0;j<3;j++){
   double z=0;for(int i=0;i<18;i++)z+=net.h[i]*net.w[126+3*i+j];
   out[j]=tanh(z);
   next[j]=clamp(old[j]+.14*scale*(out[j]+.32*noise[j]),0.,1.);
  }
  return next;
 }
 void feedback(Vec reward,Vec direction,bool learning,bool wire){
  pulses++;double grad[180];
  for(int i=0;i<18;i++){
   double e=0;
   for(int j=0;j<3;j++){
    int k=126+i*3+j;
    double credit=j==2?reward[2]:.55*reward[j]+.45*reward[2];
    double delta=credit*direction[j]*(1-out[j]*out[j]);
    grad[k]=delta*net.h[i];e+=delta*net.w[k];
   }
   for(int j=0;j<7;j++)grad[18*j+i]=net.x[j]*e*(1-net.h[i]*net.h[i]);
  }
  for(int j=0;j<3;j++){feeling[j]=reward[j];trace[j]=.75*trace[j]+.25*reward[j];}
  if(!learning)return;
  for(int k=0;k<180;k++){
   net.u[k]=.98*net.u[k]+.02*grad[k];
   net.w[k]=clamp(net.w[k]+.003*net.m[k]*(grad[k]-.0005*net.w[k]),-3.,3.);
  }
  if(wire&&pulses%400==0){net.replace(0,7,18);net.replace(126,18,3);}
 }
};
Vec branches(float *a,int j,Action state){
 Vec y{};
 for(int k=0;k<2;k++){
  double x=2*state[k];int i=min(1,int(x));double f=x-i;
  y[k]=(1-f)*pred(a,j,k+i)+f*pred(a,j,k+i+1);
 }
 y[2]=state[2]*y[0]+(1-state[2])*y[1];
 return y;
}
Vec judge(float *a,int b,int step,Action before,Action after){
 Vec u{},v{},r{};
 for(int j=step;j<b;j+=8){
  auto p=branches(a,j,before),q=branches(a,j,after);
  for(int k=0;k<3;k++){u[k]+=abs(p[k]-a[j]);v[k]+=abs(q[k]-a[j]);}
 }
 for(int k=0;k<3;k++){
  double prev=exp(-u[k]*8/b/.015),now=exp(-v[k]*8/b/.015);
  r[k]=tanh(12*((now-prev)+2*(pow(now,4)-pow(prev,4))));
 }
 return r;
}
