// Independent scan of integer v intervals. No floating-point decisions.
// Compile using c++ -O3 -std=c++17 fast.cpp -o fast
#include <algorithm>
#include <cassert>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>
using namespace std;
using I=long long;
using Wide=__int128_t;
void sweep(I L,I x,bool sort_values){
    assert(2<=L && L<=1600 && x>=1 && x<=65536);
    vector<pair<I,I>> values;
    if(sort_values) values.reserve((size_t)(.012*L*L*L*L/x)+100);
    I total=0,maxnum=0,maxden=1,wp=0,wq=0,wu=0,wv=0;
    for(I p=1;p<L;p++)for(I q=1;q<=L-p;q++){
        const I s=p+q;
        for(I u=1;u<=L;u++){
            if(u*u<=3*p*q)continue; // D(u)<=0
            const I a=p*p+u*u;
            auto den=[&](I v){return v*(2*s*u-p*v)-q*(u*u+3*p*s);};
            auto num=[&](I v){I b=q*q+v*v;return (p*b+q*a)*(s*s+(u-v)*(u-v))-s*a*b;};
            auto pass=[&](I v){return num(v)>(Wide)x*L*L*den(v);};
            I lo=0,hi=u;
            while(hi-lo>1){I m=(hi+lo)/2;if(den(m)>0)hi=m;else lo=m;}
            I first=hi;
            if(!pass(first))continue;
            lo=first;hi=u+1;
            while(hi-lo>1){I m=(hi+lo)/2;if(pass(m))lo=m;else hi=m;}
            I last=lo;
            total+=2*(last-first+1)-(last==u);
            I n=num(first),d=den(first);
            if((Wide)n*maxden>(Wide)d*maxnum){
                maxnum=n; maxden=d;wp=p;wq=q;wu=u;wv=first;
            }
            if(sort_values) for(I v=first;v<=last;v++){
                if(v==u && q>p)continue;
                I nn=num(v),dd=den(v),g=gcd(nn,dd);
                values.emplace_back(nn/g,dd/g);
            }
        }
    }
    I distinct=-1,loss=-1;
    if(sort_values){
        assert(total==(I)values.size()*2);
        sort(values.begin(),values.end());
        distinct=unique(values.begin(),values.end())-values.begin();
        loss=total/2-distinct;
    }
    cout<<L<<","<<x<<","<<total<<","<<distinct<<","<<loss<<","<<x*total/pow(L,4)<<","<<maxnum<<","<<maxden<<","<<wp<<","<<wq<<","<<wu<<","<<wv<<endl;
}
int main(){
 cout<<setprecision(12)<<"L,x,trios,distinct,extra_pairs,scaled,Fmax_num,Fmax_den,p,q,u,v\n";
 for(I x:{4,8,12,16,20,24,28,32})sweep(x*x,x,x<=16);
 for(I L:{60,96,144,216,320,432,512})sweep(L,128,true);
 for(I L:{64,128,256,512,768,1024})sweep(L,L,true);
}
