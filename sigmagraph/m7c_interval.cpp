// M7c.5. Read the possible support through 100000. Each bit is an odd integer.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using I = int64_t;
constexpr I L=100000, S=1000000000000000LL, B=1<<19;
struct Strike { I step, next; };
I power(I x, I e, I p) {
    I y=1;
    while(e) {
        if(e&1) y=y*x%p;
        e/=2;
        x=x*x%p;
    }
    return y;
}
int main(){
    I Y, x;
    if(!(cin>>Y) || Y<=L || Y>100000000000LL) return 1;
    vector<bool> possible(L+1);
    while(cin>>x) {
        if(x<5 || x>L) return 2;
        possible[x]=true;
    }
    vector<Strike> hits;
    auto strike=[&](I p,I r){
        // First odd above L is L+1. Map r to an index modulo p.
        I j=((r-(L+1)%p+p)%p)*((p+1)/2)%p;
        hits.push_back({p,j});
    };
    constexpr I N=320000;
    vector<bool> composite(N+1);
    for(I p=2;p<=N;p++){
        if(composite[p]) continue;
        for(I j=p*p;j<=N;j+=p) composite[j]=true;
        if(p==2) continue;
        if(p*p<=Y){
            I j=max(I(0),(p*p-(L+1))/2);
            I start=((p-(L+1)%p)%p)*((p+1)/2)%p;
            hits.push_back({p,max(start,j)});
        }
        if(p<=L && p%3==1 && !possible[p]){
            I a=1;
            for(I g=2;a==1 && g<p;g++) a=power(g,(p-1)/3,p);
            if(a==1 || (a*a+a+1)%p) return 3;
            strike(p,a);
            strike(p,p-1-a);
        }
    }
    array<uint64_t,B/64> bits;
    I count=0,units=0;
    for(I lo=0;lo<(Y-L+1)/2;lo+=B){
        bits.fill(0);
        for(auto &h:hits){
            I i=h.next;
            for(;i<B;i+=h.step) bits[i/64]|=uint64_t(1)<<(i%64);
            h.next=i-B;
        }
        for(I j=0;j<B/64;j++){
            uint64_t w=~bits[j];
            while(w){
                I p=L+1+2*(lo+64*j+__builtin_ctzll(w));
                if(p<=Y) {count++; units+=(S+p-1)/p;}
                w&=w-1;
            }
        }
    }
    cout<<count<<" "<<units<<endl;
}
