#include "system.hpp"
#include "actor.hpp"
const int K=6;
const Vec masks[K]={{1,1,1},{1,.1,.1},{.1,1,.1},{.1,.1,1},{1,1,.15},{.4,.4,1}};
struct Case{float a[1280];Vec noise[8];int b;};
struct Team{
 Actor minds[K]; string order;
 double step[K],explore[K],share[K];int phase[K];
 double fitness=0;
};
mt19937 gen(817);
Team initial(){
 Team a{};ifstream f("origin.txt");Actor x{};
 f>>x.pulses>>x.net.changes;
 for(auto p:{x.net.w,x.net.m,x.net.u})for(int i=0;i<180;i++)f>>p[i];
 assert(f);
 for(int i=0;i<K;i++){
  a.minds[i]=x;a.step[i]=1;a.explore[i]=1;a.share[i]=(i?0.55:0);a.phase[i]=0;
 }
 a.order="0";return a;
}
vector<Case> sampleCases(int seed,int count){
 vector<Case> d(count);
 #pragma omp parallel for num_threads(6)
 for(int i=0;i<count;i++){
  System s;int stage=(i/3)%5;s.process(seed+i,d[i].a,stage);
  d[i].b=array<int,5>{128,96,64,32,16}[stage];
  for(auto& q:d[i].noise)for(double& v:q)v=s.r.u()<.5?1:-1;
 }
 return d;
}
Action control(Team& team,Case& d,bool train,bool gamma=true){
 Action s={.5,.5,.8};Vec signal{};
 for(char c:team.order)team.minds[c-'0'].begin();
 for(int t=0;t<8;t++){
  int id=team.order[t%team.order.size()]-'0';Actor& c=team.minds[id];
  for(int k=0;k<3;k++)c.feeling[k]+=(signal[k]-c.feeling[k])*team.share[id];
  Vec e=d.noise[t];for(double& v:e)v*=team.explore[id];
  // Shared 40 Hz clock, individual phase offsets, local update counters.
  int prev=c.pulses;c.pulses=t+team.phase[id];
  auto proposal=c.pulse(s,e,gamma);c.pulses=prev;
  for(int j=0;j<3;j++)proposal[j]=clamp(s[j]+team.step[id]*masks[id][j]*(proposal[j]-s[j]),0.,1.);
  signal=judge(d.a,d.b,t,s,proposal);
  c.feedback(signal,d.noise[t],train,true);s=proposal;
 }
 return s;
}
Vec score(Case& d,Action s){
 double loss=0,high=-1,actual=0,opt=0;
 for(int j=128;j<256;j++){
  double p=branches(d.a,j,s)[2],y=d.a[j];loss+=abs(p-y);opt=max(opt,y);
  if(p>high)high=p,actual=y;
 }
 return {loss/128,actual,opt};
}
void assess(Team& team,vector<Case>& panel){
 team.fitness=0;
 for(auto& d:panel)team.fitness+=score(d,control(team,d,false))[0]/panel.size();
}
bool better(const Team& a,const Team& b){return a.fitness<b.fitness;}
void save(Team& a,string file){
 ofstream o(file);o<<setprecision(17)<<a.order<<" "<<a.fitness<<"\n";
 for(int i=0;i<K;i++){
  o<<a.step[i]<<" "<<a.explore[i]<<" "<<a.share[i]<<" "<<a.phase[i]<<"\n";
  auto& m=a.minds[i];m.net.t=m.pulses;m.net.save(o);
 }
}
Team load(string file){
 ifstream f(file);Team a{};f>>a.order>>a.fitness;
 for(int i=0;i<K;i++){
  f>>a.step[i]>>a.explore[i]>>a.share[i]>>a.phase[i];
  auto& m=a.minds[i];f>>m.pulses>>m.net.changes;
  for(auto p:{m.net.w,m.net.m,m.net.u})for(int j=0;j<180;j++)f>>p[j];
 }
 assert(f);return a;
}
void evolve(){
 auto base=initial();vector<Team> pop[K];
 auto panel=sampleCases(32000000,240);
 ofstream scan("orders.csv");scan<<"order,mae\n";
 for(int size=1;size<=K;size++){
  string ids="012345";
  do{
   if(is_sorted(ids.begin()+size,ids.end())){base.order=ids.substr(0,size);pop[size-1].push_back(base);}
  }while(next_permutation(ids.begin(),ids.end()));
  auto& group=pop[size-1];
  #pragma omp parallel for num_threads(6)
  for(int i=0;i<(int)group.size();i++)assess(group[i],panel);
  sort(group.begin(),group.end(),better);
  for(auto& t:group)scan<<"T"<<t.order<<","<<setprecision(14)<<t.fitness<<"\n";
  group.resize(5);
 }
 ofstream hist("learning.csv");hist<<"round,size,order,panel_mae\n";
 normal_distribution<double> norm(0,1);
 for(int round=0;round<30;round++){
  auto practice=sampleCases(33000000+round*1000,480);
  auto validation=sampleCases(34000000+round*1000,360);
  for(int l=0;l<K;l++){
   auto& g=pop[l];
   for(int i=0;i<12;i++){
    auto a=g[gen()%5];auto& b=g[gen()%5];
    if(gen()%2)swap(a.order[gen()%(l+1)],a.order[gen()%(l+1)]);
    if(gen()%3==0){
     int j=gen()%K;
     if(a.order.find(char('0'+j))==string::npos)a.order[gen()%(l+1)]=char('0'+j);
    }
    for(char c:a.order){
     int k=c-'0';
     if(gen()%4==0)a.minds[k]=b.minds[k];
     a.step[k]=clamp(a.step[k]*exp(.38*norm(gen)),.05,1.7);
     a.explore[k]=clamp(a.explore[k]*exp(.5*norm(gen)),.02,1.6);
     a.share[k]=clamp(a.share[k]+.25*norm(gen),0.,1.);
     if(gen()%2)a.phase[k]=gen()%10;
    }
    g.push_back(a);
   }
  }
  #pragma omp parallel for num_threads(6) schedule(dynamic)
  for(int i=0;i<K*17;i++){
   auto& t=pop[i/17][i%17];
   if(i%17>=5)for(auto& d:practice)control(t,d,true);
   assess(t,validation);
  }
  for(int l=0;l<K;l++){
   auto& g=pop[l];sort(g.begin(),g.end(),better);g.resize(5);
   hist<<round<<","<<l+1<<",T"<<g[0].order<<","<<g[0].fitness<<endl;
   save(g[0],"checkpoints/"+to_string(round)+"_"+to_string(l+1)+".txt");
  }
 }
}
#ifndef EVALUATE
int main(){evolve();}
#endif
