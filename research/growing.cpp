// Held-out joint-limit path. Integer x=sqrt(L). No distinct-setting sort.
#include <cmath>
#include <iomanip>
#include <iostream>
using namespace std;
using I=long long;
int main(){
 for(I x:{4,8,12,16,20}){
     I L=x*x,n=0;
     for(I p=1;p<L;++p)for(I q=1;q<=L-p;++q)
     for(I u=1;u<=L;++u)for(I v=1;v<=u;++v){
         I a=p*p+u*u,b=q*q+v*v,h=(p+q)*(p+q)+(u-v)*(u-v);
         if((a-h)*(b-h)>=0)continue;
         I d=(p*a+q*b)-(p+q)*h;
         if(d>0 && (p*b+q*a)*h-(p+q)*a*b > x*L*L*d)
             n+=1+(v<u);
     }
     cout<<L<<" "<<x<<" "<<n<<" "<<setprecision(10)<<x*n/pow(L,4)<<endl;
 }
}
