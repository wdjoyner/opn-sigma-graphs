// Conditional cofactor sieve. Compile with g++ -O3 -std=c++17.
#include <iostream>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <stdexcept>
using namespace std;
using U = uint64_t;
using W = __uint128_t;
struct Mask {
    vector<U> w;
    Mask(U end): w(end/128+1,~U(0)) {}
    bool has(U n) const {return (w[n/128]>>((n/2)%64))&1;}
    void erase(U n){w[n/128]&=~(U(1)<<((n/2)%64));}
};
U power(U b,U e,U q){
    U a=1;
    while(e){
        if(e&1) a=W(a)*b%q;
        b=W(b)*b%q;
        e>>=1;
    }
    return a;
}
template<class Visit> void hits(U q,U end, Visit visit){
    U r=1;
    for(U b=2;r==1;b++) r=power(b,(q-1)/3,q);
    for(U x:{r,q-1-r})
        for(U s=(x%2?x:x+q);s<=end;s+=2*q) visit(s);
}
int main(int argc,char** argv){
    U end=argc==2?stoull(argv[1]):4000000000ULL;
    if(end<=100000 || end>4000000000ULL) return 1;
    vector<bool> retained(100001);
    U t;
    while(cin>>t) retained.at(t)=true;
    if(count(retained.begin(),retained.end(),true)!=322) return 2;
    Mask prime(end);
    prime.erase(1);
    for(U q=3;q*q<=end;q+=2) if(prime.has(q))
        for(U n=q*q;n<=end;n+=2*q) prime.erase(n);
    Mask ordinary=prime, euler=prime;
    vector<U> absent;
    for(U q=5;q<=100000;q+=2) if(prime.has(q)){
        if(q%3==1 && !retained[q])
            hits(q,end,[&](U s){ordinary.erase(s);});
        if(q<=1500 && q!=619 && q!=1093){
            absent.push_back(q);
            for(U n=2*q-1;n<=end;n+=2*q) euler.erase(n);
        }
    }
    for(U s=1;s<=100000;s+=2) ordinary.erase(s);
    vector<uint32_t> offset;
    vector<U> rem;
    for(U i=0;i<ordinary.w.size();i++){
        offset.push_back(rem.size());
        U word=ordinary.w[i];
        while(word){
            U s=128*i+2*__builtin_ctzll(word)+1;
            if(s<=end) rem.push_back((s*s+s+1)/(s%3==1?3:1));
            word&=word-1;
        }
    }
    cerr<<"candidates "<<rem.size()<<endl;
    for(U q=7;q<=end;q+=6){
        if(q<=100000 ? !retained[q] :
            !(ordinary.has(q) || (q%4==1 && euler.has(q)))) continue;
        hits(q,end,[&](U s){
            if(!ordinary.has(s)) return;
            U prefix=(U(1)<<((s/2)%64))-1;
            U i=offset[s/128]+__builtin_popcountll(ordinary.w[s/128]&prefix);
            U& v=rem.at(i);
            if(v%q) throw logic_error("root");
            do {v/=q;} while(v%q==0);
        });
    }
    U scale=1000000000000000000ULL, bound=scale, kept=0, units=0, i=0;
    for(U s=100001;s<=end;s+=2) if(ordinary.has(s)){
        U v=rem.at(i++);
        if(v!=1){
            if(v<=end || power(2,v-1,v)!=1) continue;
            bool o=true, e=v%4==1;
            for(U q:absent){
                U x=v%q;
                if((x*x+x+1)%q==0) o=false;
                if(x==q-1) e=false;
                if(!o && !e) break;
            }
            if(!o && !e) continue;
        } else units++;
        kept++;
        W next=(W(bound)*s+s-2)/(s-1);
        if(next>~U(0)) throw overflow_error("product");
        bound=U(next);
    }
    cout<<end<<" "<<i<<" "<<kept<<" "<<units<<" "<<bound<<endl;
}
