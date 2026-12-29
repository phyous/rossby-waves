// Direct integer census. Run with c++ -std=c++17 -O3 triads.cpp -o triads && ./triads
// Positive-x vectors (p,u),(q,-v). This sign convention removes exchange symmetry.
// Bounds chosen for L<=216 and X<=65536. For larger sweeps review all integer widths.
#include <iostream>
#include <iomanip>
#include <algorithm>
#include <vector>
#include <utility>
#include <cmath>
#include <numeric>
#include <cassert>
using namespace std;
using I=long long;
using J=__int128;
int main(){
 cout<<setprecision(8);
 for(I L:{30,60,96,144,216}){
   constexpr int n=14;
   I x[n]={0,1,2,4,8,16,32,64,128,256,512,2048,8192,65536};
   I cnt[n]={}, unique_cnt[n]={}, integer=0, ties=0, ities=0, zero=0;
   I start=L<=96?0:8;
   vector<pair<I,I>> vals;
   for(I p=1;p<L;++p) for(I q=1;q<=L-p;++q)
   for(I u=1;u<=L;++u) for(I v=1;v<=L;++v){
     I A=p*p+u*u, B=q*q+v*v, C=(p+q)*(p+q)+(u-v)*(u-v);
     if((A-C)*(B-C)>=0) continue;
     I den=(p*A+q*B)-(p+q)*C, num=(p*B+q*A)*C-(p+q)*A*B;
     if (den<=0 || num<0) continue;
     if (num==0) { ++zero; continue; }
     if(L==60){
       integer+=num%den==0;ties+=p==q;ities+=p==q&&num%den==0;
       J X=A*(J)den+num,Y=B*(J)den+num,Z=C*(J)den+num;
       assert(p*Y*Z+q*X*Z==(p+q)*X*Y);
     }
     for(int j=0;j<n && num>x[j]*L*L*den;++j) ++cnt[j];
     if(num>start*L*L*den){
       I g=gcd(num,den);vals.push_back({num/g,den/g});
     }
   }
   sort(vals.begin(),vals.end());
   vals.erase(unique(vals.begin(),vals.end()),vals.end());
   for(auto [num,den]:vals) for(int j=0;j<n && num>x[j]*L*L*den;++j) ++unique_cnt[j];
   if (L==60) {
     cout<<"# L=60 p=q ties "<<ties<<" integer ties "<<ities<<" F=0 "<<zero<<" integer positive "<<integer<<"\n";
     assert(vals.size()==308544 && cnt[0]+ties+zero==633360 && integer+ities+zero==22460);
   }
   cout<<"# L x trios distinct_F x*N/L^4 x*2*distinct/L^4\n";
   for(int j=0;j<n;++j) {
     cout<<L<<" "<<x[j]<<" "<<cnt[j]<<" ";
     if(x[j]>=start)cout<<unique_cnt[j];else cout<<"-";
     cout<<" "<<x[j]*cnt[j]/pow(L,4)<<" ";
     if(x[j]>=start)cout<<2*x[j]*unique_cnt[j]/pow(L,4);else cout<<"-";
     cout<<"\n";
   }
   cout<<flush;
 }
}
