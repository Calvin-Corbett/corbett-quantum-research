#define TEST
#include "math.cpp"
template<int D>struct L{
 float w[D][32],b[32],out[32],bias;
 float forward(const float *x,float *h)const{
  for(int j=0;j<32;j++)h[j]=b[j];
  for(int i=0;i<D;i++){
   #pragma omp simd
   for(int j=0;j<32;j++)h[j]+=w[i][j]*x[i];
  }
  float v=bias;
  #pragma omp simd reduction(+:v)
  for(int j=0;j<32;j++){h[j]=tanhf(h[j]);v+=out[j]*h[j];}
  return v;
 }
 void back(L& g,const float*x,const float*h,float e,float*dx=nullptr)const{
  float z[32];g.bias+=e;
  for(int j=0;j<32;j++){g.out[j]+=e*h[j];z[j]=e*out[j]*(1-h[j]*h[j]);g.b[j]+=z[j];}
  for(int i=0;i<D;i++){
   for(int j=0;j<32;j++)g.w[i][j]+=x[i]*z[j];
   if(dx&&i<2){float y=0;for(int j=0;j<32;j++)y+=w[i][j]*z[j];dx[i]=y;}
  }
 }
};
struct Brain{L<16>a;L<36>b;L<7>gate;};
const int D=sizeof(Brain)/4;
struct Adam{
 Brain p{},m{},v{};
 void init(){ifstream f("initial",ios::binary);f.read((char*)&p,sizeof(p));assert(f);}
 void update(Brain*gr,int n,float lr){
  auto P=(float*)&p,M=(float*)&m,V=(float*)&v;
  for(int j=0;j<D;j++){
   float g=0;for(int i=0;i<8;i++)g+=((float*)&gr[i])[j];g/=n;
   M[j]=.9f*M[j]+.1f*g;V[j]=.999f*V[j]+.001f*g*g;
   P[j]-=lr*M[j]/(sqrtf(V[j])+1e-7f);
  }
 }
};
struct Rule{
 float a,b,c;
 Rule(Action s){
  double x=2*s[0],y=2*s[1],t=s[2];
  a=.25*(t*(1-abs(1-x))+(1-t)*max(0.,1-y));
  b=.25*(t*max(0.,x-1)+(1-t)*(1-abs(1-y)));
  c=.25-a-b;
 }
};
float calc(const Brain& p,Brain* g,float*x,float*z,float aa,float bb,float t,Rule r,float* record=nullptr){
 float h[32],k[32],l[32];
 float a=aa+p.a.forward(x,h),b=bb+p.b.forward(z,k);
 float F[]={a,b,aa,bb,x[0],x[1],a-b};
 float w=.5f+.5f*tanhf(p.gate.forward(F,l));
 float pred=(.75f*(1-w)+r.a)*a+(.75f*w+r.b)*b+r.c*aa;
 if(record){record[0]=t;record[1]=aa;record[2]=a;record[3]=b;record[4]=aa;}
 if(g){
  auto grad=[](float e){return e/sqrtf(e*e+.0001f);};
  float e=grad(pred-t),dx[2];
  // Include the difference feature's derivative.
  float eg=e*1.5f*w*(1-w)*(b-a);
  p.gate.back(g->gate,F,l,eg,dx);
  float diff=0;for(int j=0;j<32;j++)diff+=eg*(1-l[j]*l[j])*p.gate.out[j]*p.gate.w[6][j];
  p.a.back(g->a,x,h,e*(.75f*(1-w)+r.a)+dx[0]+diff+.12f*grad(a-t));
  p.b.back(g->b,z,k,e*(.75f*w+r.b)+dx[1]-diff+.12f*grad(b-t));
 }
 return pred;
}
Action advance(Model&m,float rec[][5],int n){
 Case d{};d.b=32;RNG rng{(n+781ULL)*133731791ULL};
 for(int j=0;j<32;j++)for(int k=0;k<5;k++)d.a[256*k+j]=rec[j][k];
 for(auto& v:d.noise)for(double &x:v)x=rng.u()<.5?1:-1;
 return decide(m,d,true);
}
void checkpoint(string stem,Adam& a,Model&m,Action s){
 ofstream f(stem+".bin",ios::binary);f.write((char*)&a,sizeof(a));f.write((char*)&s,sizeof(s));storeModel(m,stem+".txt");
}
