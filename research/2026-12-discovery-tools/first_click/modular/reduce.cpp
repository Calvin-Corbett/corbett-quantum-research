#include <algorithm>
#include <cstdint>
#include <vector>
using namespace std;
constexpr int P=1000003;
int inv(int a){long long v=1,u=a;for(int n=P-2;n;n>>=1,u=u*u%P)if(n&1)v=v*u%P;return v;}
// Nullspace basis. Each row operation preserves all exact modular solutions.
extern "C" int kernel(int64_t*A,int m,int n,int64_t*out){
 vector<int> piv;int r=0;
 for(int j=0;j<n&&r<m;j++){
  int i=r;while(i<m&&!A[i*n+j])i++;if(i==m)continue;
  auto row=A+r*n;
  if(i!=r)for(int k=j;k<n;k++)swap(row[k],A[i*n+k]);
  auto q=inv(row[j]);for(int k=j;k<n;k++)row[k]=row[k]*q%P;
  for(int l=r+1;l<m;l++){
   auto b=A+l*n;auto h=P-b[j];if(h==P)continue;
   for(int k=j;k<n;k++)b[k]=(b[k]+h*row[k])%P;
  }
  piv.push_back(j);r++;
 }
 int count=0;
 for(int j=0;j<n&&count<4;j++)if(!binary_search(piv.begin(),piv.end(),j)){
  auto v=out+n*count++;v[j]=1;
  for(int i=r-1;i>=0;i--){long long t=0;int k=piv[i];for(int l=k+1;l<n;l++)t+=v[l]*A[i*n+l];v[k]=(P-t%P)%P;}
 }
 return count;
}
