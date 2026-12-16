#include "layers.hpp"
static Adam opt;
static Model team;
static Action command;
static long long iter; static float updateRate=.0001;
extern "C" void init(const char* path,int n){
 string name(path);ifstream f(name+".bin",ios::binary);
 f.read((char*)&opt,sizeof opt);f.read((char*)&command,sizeof command);assert(f);
 team=restore(name+".txt");iter=n;
}
extern "C" void dump(const char* path){
 checkpoint(path,opt,team,command);
}
extern "C" void basepart(int which){
 Adam base;Action s;ifstream f("best.bin",ios::binary);f.read((char*)&base,sizeof base);f.read((char*)&s,sizeof s);
 if(which==1)opt.p.a=base.p.a;
 if(which==2)opt.p.b=base.p.b;
 if(which==3)opt.p.gate=base.p.gate;
 if(which==4)command=s;
}
extern "C" void score(float*rows,int count,float*res,int learn){
 Brain grads[8]{};float rec[32][5]{};
 assert(!learn||count==64);
 for(int j=0;j<count;j++){
  auto r=rows+55*j;
  float tmp[5];res[j]=calc(opt.p,learn?&grads[j%8]:nullptr,r,r+16,r[52],r[53],learn?r[54]:0,Rule(command),tmp);
  if(learn&&j%2==iter%2)for(int k=0;k<5;k++)rec[j/2][k]=tmp[k]*.04f;
 }
 if(learn){
  opt.update(grads,count,updateRate);command=advance(team,rec,(iter%1000000000)+8000000);iter++;
 }
}
// Frozen controller rollout on completed training records only.
extern "C" void calibrate(float*rows,int old){
 Model m=old?restore("best.txt"):team;
 Action s={};Adam baseline;ifstream f("best.bin",ios::binary);f.read((char*)&baseline,sizeof baseline);f.read((char*)&s,sizeof s);
 Action mean{};
 for(int n=0;n<32;n++){
  Case d{};d.b=32;RNG rng{(n+782ULL)*133731791ULL};
  for(int j=0;j<32;j++){
   auto r=rows+55*(n*32+j);float tmp[5];
   calc(baseline.p,nullptr,r,r+16,r[52],r[53],r[54],Rule(s),tmp);
   for(int k=0;k<5;k++)d.a[k*256+j]=tmp[k]*.04f;
  }
  for(auto& v:d.noise)for(double &x:v)x=rng.u()<.5?1:-1;
  auto cmd=decide(m,d,false);
  for(int k=0;k<3;k++)mean[k]+=cmd[k]/32;
 }
 command=mean;
}
