#include "cost.hpp"
using V=array<double,NPTS>;
using path_t=vector<int>;
const int ops[]={0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,21};
struct Task{V X[4],y;};
struct Node{V a;path_t path;float val;int jumps=0;};
V act(const Task&t,const V&v,int j){
 V a;auto& x=t.X[j%3];
 for(int i=0;i<NPTS;i++)switch(j/3){
  case 0:a[i]=v[i]+x[i];break;case 1:a[i]=v[i]-x[i];break;
  case 2:a[i]=v[i]*x[i];break;case 3:a[i]=v[i]/x[i];break;
  case 4:a[i]=x[i]-v[i];break;case 5:a[i]=x[i]/v[i];break;
  case 6:a[i]=1/v[i];break;case 7:a[i]=-v[i];break;
 }
 return a;
}
bool closevec(const V&a,const V&b){
 for(int j=0;j<NPTS;j++)if(!isfinite(a[j])||!isfinite(b[j])||abs(a[j]-b[j])>1e-6*(1+abs(a[j])))return false;
 return true;
}
uint64_t fingerprint(const V&v){
 uint64_t k=73;for(int j=0;j<5;j++)k=k*1000000007ULL+int64_t(llround(v[j]/(1+abs(v[j]))*1e6));return k;
}
struct Search {
 Task t;Sample f;unordered_map<uint64_t,vector<Node>> tails;
 Search(const Task&task):t(task){
  for(int i=0;i<3;i++)copy(t.X[i].begin(),t.X[i].end(),f.X[i]);
  for(int j=0;j<4;j++){
   tails[fingerprint(t.X[j])].push_back({t.X[j],{j},0});
   for(int op:ops){
    auto a=act(t,t.X[j],op);tails[fingerprint(a)].push_back({a,{j,op},0});
   }
  }
 }
 path_t solve(const Learner&l,int mode,int width,int &cost){
  vector<Node> beam{{t.y,{},0}};
  unordered_set<uint64_t> seen;seen.insert(fingerprint(t.y));
  for(int depth=0;depth<=18;depth++){
   vector<Node> next;
   for(auto& n:beam){
    auto where=tails.find(fingerprint(n.a));
    if(where!=tails.end())for(auto&q:where->second)if(closevec(n.a,q.a)){
     auto ret=q.path;for(auto it=n.path.rbegin();it!=n.path.rend();it++)ret.push_back(undo(*it));
     V z=t.X[ret[0]];for(int j=1;j<(int)ret.size();j++)z=act(t,z,ret[j]);
     if(closevec(z,t.y))return ret;
    }
    if(depth==18)continue;
    for(int op:ops){
     if(!n.path.empty()&&undo(op)==n.path.back())continue;
     auto z=act(t,n.a,op);bool ok=true;
     for(int i=0;i<NPTS;i++){if(!(abs(z[i])<10000)){ok=false;break;}f.Z[i]=z[i];}
     if(!ok)continue;
     auto hash=fingerprint(z);if(!seen.insert(hash).second)continue;
     float rank;
     if(mode==0)rank=double((hash*0x9e3779b97f4a7c15ULL)>>12)*0x1p-52;
     else if(mode==1){
      float a[16],b[36];f.features(a,b);rank=-max({a[5],a[9],a[13]});
     }else rank=l.rank(f);
     next.push_back({z,n.path,rank});next.back().path.push_back(op);cost++;
    }
   }
   if(next.empty())break;
   int keep=min(width,int(next.size()));
   partial_sort(next.begin(),next.begin()+keep,next.end(),[](const Node&a,const Node&b){return a.val<b.val;});
   next.resize(keep);beam.swap(next);
  }
  return {};
 }
};
#ifndef HYBRID
int main(int argc,char**argv){
 string path=argc>1?argv[1]:"ck/100000";Learner original("blend"),early("ck/10000"),full(path);
 vector<Task> input;Task t;
 while(cin>>t.X[0][0]){
  for(int i=1;i<3*NPTS;i++)cin>>t.X[i/NPTS][i%NPTS];t.X[3].fill(1);
  for(double&v:t.y)cin>>v;
  assert(cin);input.push_back(t);
 }
 vector<string> output(input.size());
 #pragma omp parallel for num_threads(8) schedule(dynamic)
 for(int i=0;i<(int)input.size();i++){
  Search solve(input[i]);ostringstream out;
  for(int m=0;m<5;m++){
   path_t res;int cost=0,width=0;
   for(int w:{8,32,96}){
    width=w;res=solve.solve(m==2?original:m==3?early:full,m,w,cost);
    if(res.size())break;
   }
   out<<i<<" "<<m<<" "<<width<<" "<<cost;for(int j:res)out<<" "<<j;out<<"\n";
  }
  output[i]=out.str();
 }
 for(auto&v:output)cout<<v; return 0;
}
#endif
