#include <omp.h>
#include "layers.hpp"
constexpr int NPTS=12;
struct Sample {
 float X[3][NPTS],Z[NPTS];
 void start(RNG&r,int base){
  for(auto &a:X)for(float &v:a)v=.38f+1.48f*r.u();
  for(int j=0;j<NPTS;j++)Z[j]=base==3?1:X[base][j];
 }
 // Linear fractional actions, all reversible on generic inputs.
 void move(int op){
  float *v=X[op%3];
  switch(op/3){
   case 0:for(int j=0;j<NPTS;j++)Z[j]+=v[j];break;
   case 1:for(int j=0;j<NPTS;j++)Z[j]-=v[j];break;
   case 2:for(int j=0;j<NPTS;j++)Z[j]*=v[j];break;
   case 3:for(int j=0;j<NPTS;j++)Z[j]/=v[j];break;
   case 4:for(int j=0;j<NPTS;j++)Z[j]=v[j]-Z[j];break;
   case 5:for(int j=0;j<NPTS;j++)Z[j]=v[j]/Z[j];break;
   case 6:for(int j=0;j<NPTS;j++)Z[j]=1/Z[j];break;
   case 7:for(int j=0;j<NPTS;j++)Z[j]=-Z[j];break;
  }
 }
 bool valid(){
  for(float z:Z){uint32_t bits;memcpy(&bits,&z,4);if((bits&0x7fffffffU)>=0x461c4000U)return false;}
  return true;
 }
 void features(float *a,float*b) const{
  float y[NPTS];float mean=0,ss=0,mag=0;
  for(int i=0;i<NPTS;i++){
   y[i]=Z[i]/(1+fabsf(Z[i]));mean+=y[i];ss+=y[i]*y[i];mag+=fabsf(y[i]);
  }
  mean/=NPTS;float scale=sqrtf(max(0.f,ss/NPTS-mean*mean)+1.e-6f);
  a[0]=mean;a[1]=scale;a[2]=mag/NPTS;a[3]=ss/NPTS;
  for(int j=0;j<3;j++){
   float m=0,xy=0,xx=0,diff=0;
   for(int i=0;i<NPTS;i++){
    float x=X[j][i]-1.12f;
    m+=x;xx+=x*x;xy+=x*(y[i]-mean);diff+=fabsf(y[i]-X[j][i]/(1+X[j][i]));
    b[12*j+i]=x*(y[i]-mean)/(scale+.04f);
   }
   float corr=xy/(scale*sqrtf(max(0.f,NPTS*xx-m*m)+1e-5f));
   a[4+4*j]=corr;a[5+4*j]=fabsf(corr);a[6+4*j]=diff/NPTS;a[7+4*j]=xy/NPTS;
  }
 }
};
inline int undo(int op){
 int t=op/3;return t<4?op+((t%2)?-3:3):op;
}
struct Learner{
 Adam o;Action cmd;
 Learner(string name){ifstream f(name+".bin",ios::binary);f.read((char*)&o,sizeof o);f.read((char*)&cmd,sizeof cmd);assert(f);}
 float rank(const Sample&v,Brain*g=nullptr,float label=0,float*rec=nullptr) const{
  float a[16],b[36];v.features(a,b);
  return calc(o.p,g,a,b,.03f*a[1],.02f*a[3],label,Rule(cmd),rec);
 }
};
inline int generate(uint64_t id,int cap,Sample&v){
 RNG r{(id+54713093ULL)*0x9e3779b97f4a7c15ULL};
 for(;;){
  int base=int(r.u()*4),len=1+int(r.u()*cap);v.start(r,base);
  int prev=-100;
  for(int i=0;i<len;i++){
   int op;
   do{op=int(r.u()*20);if(op==19)op=21;}
   while((i&&op==undo(prev)) || (!i&&base==op%3&& (op/3==1||op/3==3||op/3==4||op/3==5)));
   v.move(op);prev=op;
  }
  if(v.valid())return len;
 }
}
