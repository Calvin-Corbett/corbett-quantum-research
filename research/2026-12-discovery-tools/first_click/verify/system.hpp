#include <bits/stdc++.h>
using namespace std;
struct RNG{
 uint64_t x;
 double u(){x^=x<<13;x^=x>>7;x^=x<<17;return ((x>>11)+.5)*0x1p-53;}
 double g(){return (u()+u()+u()+u()+u()+u()-3)*1.41421356237;}
};
struct System{
 double y[8192],z[4096],G[2][9],c[3];int t;RNG r;
 void build(int i,double *x){
  double p=t==2?x[0]*c[0]+x[1]*c[1]+x[2]*c[2]:.5+(x[0]-x[4]-x[8])/6;
  y[i]=p;
  if(i>=4096)return;
  z[i]=clamp(p+r.g()*sqrt(max(0.,p*(1-p))/4096.),0.,1.);
  for(int k=0;k<2;k++){
   double w[9],*m=G[k];
   for(int l=0;l<(t==2?3:9);l+=3)for(int j=0;j<3;j++)
    w[l+j]=x[l]*m[j]+x[l+1]*m[j+3]+x[l+2]*m[j+6];
   build(i*2+k,w);
  }
 }
 void init(int seed){
  t=seed%3; if(t==2)t=3;r.x=(seed+1234567ULL)*0x9e3779b97f4a7c15ULL;
  double x[9]={1,0,0,0,1,0,0,0,1};
  if(t==2){
   auto draw=[&](double* v){double s=0;for(int i=0;i<3;i++){v[i]=pow(r.u(),4);s+=v[i];}for(int i=0;i<3;i++)v[i]/=s;};
   for(auto &m:G)for(int i=0;i<9;i+=3)draw(m+i);
   draw(x);for(auto &a:c)a=r.u();
  }else for(auto &m:G){
   double a=6.283185307179586*r.u(),b=6.283185307179586*r.u(),v=r.u();
   double w=sqrt(v)*cos(a),p=sqrt(v)*sin(a),q=sqrt(1-v)*cos(b),s=sqrt(1-v)*sin(b);
   if(t==3){w=cos(a);p=sin(a);q=s=0;}
   double M[]={1-2*(q*q+s*s),2*(p*q-s*w),2*(p*s+q*w),2*(p*q+s*w),1-2*(p*p+s*s),2*(q*s-p*w),2*(p*s-q*w),2*(q*s+p*w),1-2*(p*p+q*q)};
   double f=t==1?.72+.26*r.u():1;for(int i=0;i<9;i++)m[i]=M[i]*f;
  }
  build(1,x);
 }
 void feat(int i,double* x){
  x[0]=1;for(int k=1;k<16;k++){int l=1<<(31-__builtin_clz(k));x[k]=z[(i-1)*l+k]-.5;}
 }
 void process(int seed,float *out,int stage,int family=0){
  if(!family)init(seed);
  else {
   r.x=(seed+1234567ULL)*0x9e3779b97f4a7c15ULL;
   double a=.1+.8*r.u(),b=.1+.8*r.u(),c=2*r.u()-1,d=2*r.u()-1;
   double v[8192];v[1]=r.u();
   for(int i=1;i<8192;i++){
    if(i>1){
     double x=v[i/2],k=i%2?a:b,h=i%2?c:d;
     if(family==1)v[i]=k*x+(1-k)*(.5+.5*h);
     if(family==2)v[i]=x+4*h;
     if(family==3)v[i]=k*x*x+(1-k)*(.5+.5*h);
     if(family==4)v[i]=.5+.49*sin((1+3*k)*x+2*h);
     if(family==5)v[i]=(2.7+1.25*k)*x*(1-x);
    }
    y[i]=family==2?.5+.49*cos(v[i]):v[i];
    if(i<4096)z[i]=clamp(y[i]+r.g()*sqrt(max(0.,y[i]*(1-y[i]))/4096.),0.,1.);
   }
  }
  double A[16][16]={},B[16][16]={},X[272][16];
  for(int n=0;n<16;n++){
   int start=n<8?128:256, row=start+(n%8)*(start/8)+int(r.u()*(start/8));
   feat(row,X[n]);out[n*16]=row;
  }
  int budgets[]={127,96,64,48,32};  for(int i=1;i<=budgets[stage];i++){
   double x[16];feat(i,x);
   for(int j=0;j<16;j++)for(int k=0;k<16;k++){
    A[j][k]+=x[j]*x[k];B[j][k]+=x[j]*(z[16*i+k]-.5);
   }
  }
  for(int h=0;h<4;h++){
   double L[16][16],W[16][16];memcpy(W,B,sizeof B);memcpy(L,A,sizeof A);
   double reg[]={.0001,.008,.08,.8};
   for(int j=0;j<16;j++){
    L[j][j]+=reg[h];
    double inv=1/L[j][j];
    for(int i=j+1;i<16;i++){
     double f=L[i][j]*inv;for(int k=j+1;k<16;k++)L[i][k]-=f*L[j][k];
     for(int k=0;k<16;k++)W[i][k]-=f*W[j][k];
    }
   }
   for(int j=15;j>=0;j--)for(int k=0;k<16;k++){
    double a=W[j][k];for(int i=j+1;i<16;i++)a-=L[j][i]*W[i][k];W[j][k]=a/L[j][j];
   }
   for(int n=0;n<16;n++){
    double temp[16]={};for(int i=0;i<16;i++)for(int k=0;k<16;k++)temp[k]+=X[n][i]*W[i][k];
    for(int k=0;k<16;k++)out[256*(h+1)+16*n+k]=clamp(temp[k]+.5,0.,1.);
   }
  }
  for(int n=0;n<16;n++){
   int idx=out[16*n];for(int k=0;k<16;k++)out[n*16+k]=n<8?z[idx*16+k]:y[idx*16+k];
  }
 }
};

