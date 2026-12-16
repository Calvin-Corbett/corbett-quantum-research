#define HYBRID
#include "search.cpp"
using Library=vector<path_t>;
const int limit=48000;
string evaluate(const Task&t,const Learner&net,const Library&bank,int stride){
 unordered_map<uint64_t,Node> index;
 vector<Node> front;
 for(int j=0;j<4;j++){Node n{t.X[j],{j},0};front.push_back(n);index.emplace(fingerprint(n.a),n);}
 int cost=0;
 for(int i=0;i<3;i++){
  vector<Node> u;
  for(auto&n:front)for(int j:ops){
   if(cost>=4800)break;
   auto v=act(t,n.a,j);auto key=fingerprint(v);
   if(index.count(key))continue;
   cost++;auto p=n.path;p.push_back(j);u.push_back({v,p,0});index.emplace(key,u.back());
  }
  front.swap(u);
 }
 Sample f;for(int i=0;i<3;i++)copy(t.X[i].begin(),t.X[i].end(),f.X[i]);
 vector<Node> beam{{t.y,{},0}};
 unordered_set<uint64_t> seen{fingerprint(t.y)};
 for(int i=0;i<=24&&!beam.empty();i++){
  vector<Node> next;int row=0;
  for(auto&n:beam){
   auto it=index.find(fingerprint(n.a));
   if(it!=index.end()&&closevec(n.a,it->second.a)){
    auto p=it->second.path;for(auto j=n.path.rbegin();j!=n.path.rend();j++)p.push_back(undo(*j));
    V v=t.X[p[0]];for(int j=1;j<p.size();j++)v=act(t,v,p[j]);
    if(closevec(v,t.y)){ostringstream out;out<<cost<<" "<<n.jumps;for(int j:p)out<<" "<<j;return out.str();}
   }
   if(cost>=limit||i==24)continue;
   auto extend=[&](const int*seq,int length){
    if(cost+length>limit||(!n.path.empty()&&undo(*seq)==n.path.back()))return;
    V z=n.a;
    for(int j=0;j<length;j++)z=act(t,z,seq[j]);
    for(int h=0;h<NPTS;h++){if(!(abs(z[h])<10000))return;f.Z[h]=z[h];}
    if(!seen.insert(fingerprint(z)).second)return;
    cost+=length;
    float rank=net.rank(f);
    next.push_back({z,n.path,rank,n.jumps+(length>1)});auto&p=next.back().path;p.insert(p.end(),seq,seq+length);
   };
   for(int j:ops)extend(&j,1);
   if(!bank.empty()&&row%stride==0)for(auto&v:bank)extend(v.data(),v.size());
   row++;
  }
  int keep=min(256,int(next.size()));
  partial_sort(next.begin(),next.begin()+keep,next.end(),[](auto&a,auto&b){return a.val<b.val;});
  next.resize(keep);beam.swap(next);
 }
 return to_string(cost)+" 0";
}
int main(int argc,char**argv){
 Learner old("ck/100000"),net("ck/j100000");vector<Task> tasks;Task t;ifstream in(argv[1]);
 while(in>>t.X[0][0]){
  for(int i=1;i<3*NPTS;i++)in>>t.X[i/NPTS][i%NPTS];
  t.X[3].fill(1);for(double&v:t.y)in>>v;assert(in);tasks.push_back(t);
 }
 vector<Library>lib;vector<int>stride;string line;
 while(getline(cin,line)){
  istringstream q(line);string s;int k;q>>k;stride.push_back(k);lib.emplace_back();
  while(q>>s){path_t p;for(char c:s)p.push_back(c-'A');lib.back().push_back(p);}
 }
 vector<string>ans(tasks.size()*lib.size());
 #pragma omp parallel for schedule(dynamic) num_threads(8)
 for(int i=0;i<ans.size();i++){
  int m=i%lib.size();ans[i]=evaluate(tasks[i/lib.size()],m==0?old:net,lib[m],stride[m]);
 }
 for(auto&s:ans)cout<<s<<"\n";
}
