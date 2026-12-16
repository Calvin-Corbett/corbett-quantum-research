#include<bits/stdc++.h>
using namespace std;
using Vec=array<double,3>;
struct Net{
 double w[180],u[180],m[180],x[7],h[18];Vec p,hist;
 int t=0,changes=0;bool prev=false;
 void init(){ifstream f("initial.dat"); for(auto a:{w,m,u})for(int i=0;i<180;i++)f>>a[i];assert(f);}
 void replace(int off,int n,int d){
  int rows[18]={},cols[18]={};int drop=-1,add=-1;double low=1e9,high=-1;
  for(int i=0;i<n*d;i++)if(m[off+i])rows[i/d]++,cols[i%d]++;
  for(int i=0;i<n*d;i++){
   int k=off+i;double s=abs(w[k])*(abs(u[k])+.001);
   if(m[k]&&rows[i/d]>1&&cols[i%d]>1&&s<low)low=s,drop=k;
   if(!m[k]&&abs(u[k])>high)high=abs(u[k]),add=k;
  }
  if(drop>=0&&add>=0){m[drop]=w[drop]=0;m[add]=1;w[add]=clamp(2*u[add],-.1,.1);changes++;}
 }
 void update(const Vec&q,bool gamma,bool wire){
  double rate=.035*(gamma?1+.8*sin(2*M_PI*(t%5)/5):1);t++;
  if(prev){
   double target[3],sum=0,grad[180];
   for(int j=0;j<3;j++){target[j]=pow(q[j]+1e-5,4);sum+=target[j];}
   for(int i=0;i<18;i++){
    double e=0;
    for(int j=0;j<3;j++){int k=126+i*3+j;double a=target[j]/sum-p[j];grad[k]=h[i]*a;e+=w[k]*a;}
    for(int j=0;j<7;j++)grad[j*18+i]=x[j]*e*(1-h[i]*h[i]);
   }
   for(int i=0;i<180;i++){u[i]=.97*u[i]+.03*grad[i];w[i]+=rate*(grad[i]-.001*w[i])*m[i];}
   if(wire&&t%40==0){replace(0,7,18);replace(126,18,3);}
  }
  for(int j=0;j<3;j++){hist[j]=prev?.65*hist[j]+.35*q[j]:q[j];x[j]=q[j];x[j+3]=hist[j];}
  x[6]=1;prev=true;
  for(int i=0;i<18;i++){double z=0;for(int j=0;j<7;j++)z+=x[j]*w[18*j+i];h[i]=tanh(z);}
  double total=0;
  for(int j=0;j<3;j++){double z=0;for(int i=0;i<18;i++)z+=h[i]*w[126+3*i+j];total+=p[j]=exp(z);}
  for(auto &a:p)a/=total;
 }
 void save(ostream &o){
  o<<setprecision(17)<<t<<" "<<changes<<"\n";
  for(auto a:{w,m,u}){for(int i=0;i<180;i++)o<<a[i]<<" ";o<<"\n";}
 }
};
double pred(float* a,int j,int k){return a[(k+1)*256+j];}
