#include "cost.hpp"
struct Inventor{float W[65][48],U[48][63];};
struct Block{vector<int> ops;double score=0;int level=1;uint64_t key=0;};
struct Pick{
 Block b;float x[65]{},h[48]{},p[63]{};int choice[3],hits=0;double reward=0;string parent="-";
};
string code(const vector<int>&v){string s;for(int j:v)s+=char(65+j);return s;}
uint64_t signature(const vector<int>&v){
 RNG r{138301};Sample s;s.start(r,0);for(auto&z:s.Z)z=.6+r.u();
 for(int j:v)s.move(j);
 if(!s.valid())return 0;
 uint64_t k=7;for(float z:s.Z)k=k*1000003+llround(10000*z/(1+abs(z)));return k;
}
int main(){
 Inventor net;ifstream file("ck/j101000.raw",ios::binary);file.read((char*)&net,sizeof net);assert(file);
 Learner l("ck/j101000");Model m=restore("ck/j101000.txt");Brain grads[8];float rec[32][5];
 RNG rng{71719830549ULL};vector<Block>bank;unordered_set<uint64_t> simple{0,signature({})};
 for(int j=0;j<18;j++)simple.insert(signature({j}));
 ofstream log("progress.csv"),archive("archive.tsv"),events("events.tsv");
 log<<"updates,trials,successes,bank,maxdepth,mae,seconds\n";
 double start=omp_get_wtime(),loss=0;long long successes=0;
 for(int step=101000;step<102000;step++){
  Pick picks[8];
  for(auto&q:picks){
   vector<int> pre;
   if(bank.size()&&rng.u()<.50){
    auto&b=bank[int(rng.u()*bank.size())];if(b.ops.size()<6){
     pre=b.ops;q.parent=code(pre);q.b.level=b.level+1;
    }
   }
   for(int j=0;j<pre.size();j++)q.x[(j%3)*18+pre[j]]=1;
   q.x[54+pre.size()]=1;q.x[63]=1;q.x[64]=step/100000.f;
   for(int i=0;i<65;i++)if(q.x[i])for(int j=0;j<48;j++)q.h[j]+=net.W[i][j]*q.x[i];
   for(int j=0;j<48;j++){q.h[j]=tanhf(q.h[j]);for(int k=0;k<63;k++)q.p[k]+=q.h[j]*net.U[j][k]*.45f;}
   for(int a=0;a<3;a++){
    int off=a*18,n=a==2?27:18;float total=0;
    for(int j=off;j<off+n;j++)total+=(q.p[j]=expf(clamp(q.p[j],-5.f,5.f)));
    float u=rng.u();q.choice[a]=off+n-1;
    for(int j=off;j<off+n;j++){q.p[j]=.8f*q.p[j]/total+.2f/n;u-=q.p[j];if(u<=0&&q.choice[a]==off+n-1)q.choice[a]=j;}
   }
   int a=q.choice[0],b=q.choice[1]-18,t=(q.choice[2]-36)%9;
   auto &v=q.b.ops;v=pre;
   if(pre.empty())v={a,b};
   else if(t<3)v.push_back(a);
   else if(t<6)v.insert(v.begin(),b);
   else{v.insert(v.begin(),a);v.push_back(b);}
   q.b.key=signature(v);
  }
  int cap=step<30000?8:step<70000?11:14;
  #pragma omp parallel for num_threads(8) reduction(+:loss)
  for(int lane=0;lane<8;lane++){
   Brain&g=grads[lane];g=Brain{};auto&q=picks[lane];auto&v=q.b.ops;
   for(int j=0;j<1250;j++){
    uint64_t id=10000ULL*step+1250*lane+j;
    RNG r{(id+9154820571ULL)*0x9e3779b97f4a7c15ULL};
    Sample s;float target[12];int n;bool replay;
    for(;;){
     int base=int(r.u()*4);s.start(r,base);
     n=int(r.u()*(cap-1));int prev=-1;
     for(int k=0;k<n;k++){int op;do{op=int(r.u()*18);}while(prev>=0&&op==undo(prev));s.move(op);prev=op;}
     if(!s.valid())continue;
     copy(s.Z,s.Z+12,target);
     replay=bank.size()&&r.u()<.2;if(replay){
      auto&p=bank[int(r.u()*bank.size())].ops;
      for(auto it=p.rbegin();it!=p.rend();it++)s.move(undo(*it));n+=p.size();
     }else{
      int len=2+int(r.u()*min(4,cap-n-1));
      for(int k=0;k<len;k++){int op;do{op=int(r.u()*18);}while(prev>=0&&op==undo(prev));s.move(op);prev=op;}n+=len;
     }
     if(s.valid())break;
    }
    float pred=l.rank(s,&g,n*.0125f,(j%313==0)?rec[4*lane+j/313]:nullptr);
    loss+=abs(pred/.0125f-n);
    for(int op:v)s.move(op);
    bool ok=s.valid();
    for(int i=0;i<12&&ok;i++)ok=abs(s.Z[i]-target[i])<.0001f*(1+abs(target[i]));
    if(ok&&!replay){q.hits++;q.reward+=1+min(1.f,abs(pred/.0125f-n)*.1f);}
   }
  }
  l.o.update(grads,10000,.00018f/(1+.00002f*step));l.cmd=advance(m,rec,step+610000);
  Inventor grad{};double mean=0;
  for(auto&q:picks){
   successes+=q.hits;
   if(simple.count(q.b.key))q.reward=-1;
   else q.reward=log1p(q.reward)*(1+.1*q.b.ops.size());
   mean+=q.reward/8;
  }
  for(auto&q:picks){
   float dz[63]={};
   for(int a=0;a<3;a++){
    int off=18*a;for(int j=off;j<off+(a==2?27:18);j++)dz[j]=-q.p[j];
    dz[q.choice[a]]++;
   }
   float adv=.00045f*(q.reward-mean);
   for(int j=0;j<48;j++){
    float dh=0;for(int k=0;k<63;k++){grad.U[j][k]+=adv*q.h[j]*dz[k];dh+=net.U[j][k]*dz[k];}
    dh*=adv*(1-q.h[j]*q.h[j]);for(int i=0;i<65;i++)if(q.x[i])grad.W[i][j]+=q.x[i]*dh;
   }
   if(q.hits<2||simple.count(q.b.key))continue;
   auto it=find_if(bank.begin(),bank.end(),[&](auto&b){return b.key==q.b.key;});
   if(it!=bank.end()){it->score=.98*it->score+.02*q.reward;continue;}
   q.b.score=q.reward;
   int group=min(4,(int)q.b.ops.size()),count=0,weak=-1;
   for(int i=0;i<bank.size();i++)if(min(4,(int)bank[i].ops.size())==group){
    count++;if(weak<0||bank[i].score<bank[weak].score)weak=i;
   }
   if(count>=24&&bank[weak].score>=q.reward)continue;
   events<<step<<" "<<code(q.b.ops)<<" "<<q.parent<<" "<<q.hits<<" "<<q.reward<<" "<<(count>=24?code(bank[weak].ops):"-")<<"\n";
   if(count>=24)bank[weak]=q.b;else bank.push_back(q.b);
  }
  for(int j=0;j<sizeof(Inventor)/4;j++)((float*)&net)[j]=clamp(((float*)&net)[j]+((float*)&grad)[j],-2.f,2.f);
  if((step+1)%1000==0){
   string stem="ck/j"+to_string(step+1);checkpoint(stem,l.o,m,l.cmd);
   ofstream(stem+".raw",ios::binary).write((char*)&net,sizeof net);
   int d=0;for(auto&b:bank){d=max(d,b.level);archive<<step+1<<" "<<code(b.ops)<<" "<<b.level<<" "<<b.score<<"\n";}
   archive.flush();events.flush();
   log<<step+1<<","<<(step+1)*10000LL<<","<<successes<<","<<bank.size()<<","<<d<<","<<loss/10000000<<","<<omp_get_wtime()-start<<endl;loss=0;
  }
 }
}
