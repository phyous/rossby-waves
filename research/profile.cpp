// Census of cancellations on the full positive population, including the high tail.
// All polynomial products fit signed 64-bit integers at these cutoffs.
#include <cassert>
#include <iostream>
#include <numeric>
using I=long long;
using namespace std;
int main(){
  cout<<"L,x,trios,integer,primitive,gcd1,gcd_le100,gcd_le10000\n";
  for(I L:{30,60,90,120,180,240}){
    I w[3]={0,1,L},t[3]={},i[3]={},r[3]={},g[3]={},h[3]={},j[3]={};
    for(I p=1;p<L;p++)for(I q=1;q<=L-p;++q)
    for(I u=1;u<=L;u++)for(I v=1;v<=u;++v){
        if(u==v && p>=q)continue;
        I s=p+q,a=p*p+u*u,b=q*q+v*v,c=s*s+(u-v)*(u-v);
        I D=p*a+q*b-s*c, N=(p*b+q*a)*c-s*a*b;
        if(D<=0||N<=0)continue;
        assert((a-c)*(b-c)<0 && N+D*c==-s*(a-c)*(b-c));
        I d=gcd(D,N);
        bool pr=gcd(gcd(p,u),gcd(q,v))==1;
        for(int k=0;k<3;++k) if (N>w[k]*L*L*D){
            t[k]+=2;i[k]+=2*(d==D);r[k]+=2*pr;
            g[k]+=2*(d==1);h[k]+=2*(d<=100);j[k]+=2*(d<=10000);
        }
    }
    for(int k=0;k<3;k++)cout<<L<<","<<w[k]<<","<<t[k]<<","<<i[k]<<","<<r[k]<<","<<g[k]<<","<<h[k]<<","<<j[k]<<endl;
  }
}
