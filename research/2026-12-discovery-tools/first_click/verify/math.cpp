#define EVALUATE
#include "expand.cpp"
struct Model{
 Team team;
 double speed[6]={40,40,40,40,40,40},trust=.5,adapt=.2;
 double loss=0;
};
void storeModel(Model& a,string f){
 save(a.team,f);ofstream out(f,ios::app);out<<setprecision(17);
 for(double v:a.speed)out<<v<<" ";
 out<<a.trust<<" "<<a.adapt<<" "<<a.loss<<"\n";
}
Model restore(string f){
 Model a;a.team=load(f);ifstream in(f);string l;for(int i=0;i<31;i++)getline(in,l);
 for(auto &v:a.speed)in>>v;
 in>>a.trust>>a.adapt>>a.loss;assert(in);return a;
}
vector<Case> cases(int seed,int n,int family=-1){
 vector<Case> data(n);
 #pragma omp parallel for num_threads(6)
 for(int i=0;i<n;i++){
  auto& c=data[i];int f=family<0?(i%8<4?0:i%8-3):family;
  int stage=(i/24)%5;
  System s;s.process(seed+i,c.a,stage,f);
  c.b=array<int,5>{128,96,64,32,16}[stage];
  for(auto& v:c.noise)for(auto& u:v)u=s.r.u()<.5?1:-1;
 }
 return data;
}
Action decide(Model& a,Case& d,bool train,int repeats=1,bool pulse=true){
 auto &g=a.team;
 for(char id:g.order)g.minds[id-'0'].begin();
 Vec s={.5,.5,.8},shared{};
 for(int t=0;t<8*repeats;t++){
  Vec vote{},den{};
  for(char id:g.order){
   int j=id-'0';auto& c=g.minds[j];
   for(int k=0;k<3;k++)c.feeling[k]+=(shared[k]-c.feeling[k])*g.share[j];
   auto noise=d.noise[t%8];for(double &x:noise)x*=g.explore[j];
   auto next=c.pulse(s,noise,false);
   double osc=pulse?1+.45*sin(2*M_PI*(.0025*t*a.speed[j]+.1*g.phase[j])):1;
   for(int k=0;k<3;k++)next[k]=clamp(s[k]+(next[k]-s[k])*osc*g.step[j]*masks[j][k],0.,1.);
   Vec reward=judge(d.a,d.b,t%8,s,next);
   c.feedback(reward,d.noise[t%8],train,true);
   for(int k=0;k<3;k++){
    double strength=exp(a.trust*reward[2]);
    vote[k]+=strength*(next[k]-s[k])*(1+a.adapt*reward[2]);
    den[k]+=strength;
   }
  }
  shared.fill(0);
  for(char id:g.order)for(int k=0;k<3;k++)shared[k]+=g.minds[id-'0'].feeling[k]/g.order.size();
  for(int k=0;k<3;k++)s[k]=clamp(s[k]+vote[k]/den[k],0.,1.);
 }
 return s;
}
void rate(Model& m,vector<Case>& data){
 m.loss=0;
 for(auto& d:data)m.loss+=score(d,decide(m,d,false))[0]/data.size();
}
bool rankModel(const Model&a,const Model&b){return a.loss<b.loss;}
#ifndef TEST
int main(){
 normal_distribution<double> N(0,1);
 vector<Model> groups[4];int sizes[]={1,2,4,6};
 for(int k=0;k<4;k++){
  Model m;m.team=load(k==0?"selected.txt":"expanded.txt");
  if(k==2)m.team.order="2501";
  if(k==3)m.team.order="250134";
  groups[k].assign(4,m);
 }
 ofstream log("history.csv");log<<"round,size,error,trust,adapt\n";
 for(int i=0;i<24;i++){
  auto training=cases(41000000+1200*i,360);
  auto test=cases(42000000+1200*i,360);
  for(auto& g:groups)for(int n=0;n<8;n++){
   auto a=g[gen()%4];a.trust=clamp(a.trust+N(gen)*.65,0.,4.);
   a.adapt=clamp(a.adapt+.25*N(gen),0.,1.);
   auto& t=a.team;
   if(gen()%3==0){char id='0'+gen()%6;if(t.order.find(id)==string::npos)t.order[gen()%t.order.size()]=id;}
   for(char c:t.order){
    int j=c-'0';
    a.speed[j]=clamp(a.speed[j]+6*N(gen),30.,80.);
    t.phase[j]=gen()%10;
    t.step[j]=clamp(t.step[j]*exp(.35*N(gen)),.05,2.);
    t.explore[j]=clamp(t.explore[j]*exp(.45*N(gen)),.01,1.);
    t.share[j]=clamp(t.share[j]+.2*N(gen),0.,1.);
   }
   g.push_back(a);
  }
  #pragma omp parallel for num_threads(6) schedule(dynamic)
  for(int k=0;k<48;k++){
   auto& m=groups[k/12][k%12];
   if(k%12>=4)for(auto& d:training)decide(m,d,true);
   rate(m,test);
  }
  for(auto& g:groups){
   sort(g.begin(),g.end(),rankModel);g.resize(4);
   string key=to_string(g[0].team.order.size());
   log<<i<<","<<key<<","<<g[0].loss<<","<<g[0].trust<<","<<g[0].adapt<<endl;
   storeModel(g[0],"saved/"+key+"_"+to_string(i)+".txt");
  }
 }
 auto panel=cases(43000000,1440);
 for(int n:sizes){
  vector<Model> finalists(24);
  #pragma omp parallel for num_threads(6)
  for(int j=0;j<24;j++){
   auto& m=finalists[j];m=restore("saved/"+to_string(n)+"_"+to_string(j)+".txt");rate(m,panel);
  }
  sort(finalists.begin(),finalists.end(),rankModel);
  storeModel(finalists[0],"top"+to_string(n)+".txt");
  cout<<n<<" "<<finalists[0].loss<<endl;
 }
}
#endif
