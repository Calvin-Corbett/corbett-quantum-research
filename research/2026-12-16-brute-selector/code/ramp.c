// Ramp search: outcome rules get more inputs at each level. Goal: match quantum singlet
// correlations (CHSH 2.828), 50/50 marginals, no signalling, with settings chosen at random each run.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define C 64            // hidden-value cells
#define RUNS 16384
int lvl; int *TA,*TB; int K; // K = number of extra context states
int sa[RUNS],sb[RUNS],cell[RUNS];
double tgt[2][2];
unsigned s=7; unsigned rnd(){s^=s<<13;s^=s>>17;s^=s<<5;return s;}
int ctxA(int r){ // what Alice's rule is allowed to see beyond own setting + hidden value
 if(lvl==1) return 0;
 if(lvl==2) return r? sa[r-1]:0;                 // memory of own last setting
 if(lvl==3) return r? sb[r-1]:0;                 // delayed signal: Bob's previous setting
 return sb[r];}                                  // instant: Bob's current setting
int ctxB(int r){ if(lvl==1)return 0; if(lvl==2)return r?sb[r-1]:0; if(lvl==3)return r?sa[r-1]:0; return sa[r];}
double cost(double *S){double n[2][2]={0},e[2][2]={0},ma[2][2]={0},mb[2][2]={0};
 for(int r=0;r<RUNS;r++){int a=sa[r],b=sb[r];int A=TA[(a*K+ctxA(r))*C+cell[r]],B=TB[(b*K+ctxB(r))*C+cell[r]];
  n[a][b]++;e[a][b]+=A*B;ma[a][b]+=A;mb[a][b]+=B;}
 double c=0,sig=0;for(int a=0;a<2;a++)for(int b=0;b<2;b++){e[a][b]/=n[a][b];ma[a][b]/=n[a][b];mb[a][b]/=n[a][b];
  c+=fabs(e[a][b]-tgt[a][b])+fabs(ma[a][b])+fabs(mb[a][b]);}
 for(int a=0;a<2;a++)sig+=fabs(ma[a][0]-ma[a][1]);for(int b=0;b<2;b++)sig+=fabs(mb[0][b]-mb[1][b]);
 *S=fabs(e[0][0]+e[0][1]+e[1][0]-e[1][1]);return c+sig;}
int main(){double A[2]={0,M_PI/2},B[2]={M_PI/4,-M_PI/4};
 for(int a=0;a<2;a++)for(int b=0;b<2;b++)tgt[a][b]=-cos(A[a]-B[b]);
 for(int r=0;r<RUNS;r++){sa[r]=rnd()&1;sb[r]=rnd()&1;cell[r]=rnd()%C;}
 const char*nm[]={"","1 local only","2 + own memory","3 + delayed signal","4 + instant signal"};
 for(lvl=1;lvl<=4;lvl++){K=lvl==1?1:2;int n=2*K*C;TA=malloc(n*sizeof(int));TB=malloc(n*sizeof(int));
  double bestS=0,bestc=1e9,fresh=0;
  for(int rep=0;rep<6;rep++){for(int i=0;i<n;i++){TA[i]=rnd()&1?1:-1;TB[i]=rnd()&1?1:-1;}
   double S,c=cost(&S),T=0.3;
   for(long it=0;it<300000;it++){int w=rnd()&1,i=rnd()%n;int*p=w?&TA[i]:&TB[i];*p=-*p;double Sn,cn=cost(&Sn);
    if(cn<=c||exp((c-cn)/T)*4294967295.0>rnd()){c=cn;S=Sn;}else *p=-*p;T*=0.99998;}
   if(c<bestc){bestc=c;bestS=S;}
   unsigned keep=s; s=99991+rep; for(int r=0;r<RUNS;r++){sa[r]=rnd()&1;sb[r]=rnd()&1;cell[r]=rnd()%C;}
   double S2; double c2=cost(&S2); if(S2>fresh)fresh=S2; s=keep; srand(0);
   s=7; for(int r=0;r<RUNS;r++){sa[r]=rnd()&1;sb[r]=rnd()&1;cell[r]=rnd()%C;} s=keep+rep*31;}
  printf("level %-20s CHSH on search data %.3f | on FRESH runs %.3f\n",nm[lvl],bestS,fresh);fflush(stdout);free(TA);free(TB);}
}
