// Independent whole-interval replay. Run from the project root.
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

int main() {
    constexpr int X=275000000, L=100000;
    std::ifstream input("notes/m7c-5.json");
    std::string line;
    std::vector<bool> alive(L+1), excluded(X+1);
    bool reading=false;
    int size=0;
    while (std::getline(input,line)) {
        if (line.find("\"alive\"")!=std::string::npos) {reading=true; continue;}
        if (!reading) continue;
        if (line.find(']')!=std::string::npos) break;
        alive.at(std::stoi(line))=true;
        ++size;
    }
    if (size!=74) throw std::runtime_error("expected M7c.5 survivor array");
    for (int p=2;p<=X/p;p++)
        if (!excluded[p])
            for (int i=p*p;i<=X;i+=p) excluded[i]=true;
    std::vector<int> absent;
    for (int p=7;p<=L;p+=6)
        if (!excluded[p] && !alive[p]) absent.push_back(p);
    for (int p:absent) {
        for (int64_t a=1;a<p;a++) {
            if ((a*a+a+1)%p) continue;
            for (int i=int(a);i<=X;i+=p) excluded[i]=true;
        }
    }
    int n=0;
    for (int i=7;i<=L;i+=6) n+=alive[i];
    for (int i=100003;i<=X;i+=6) n+=!excluded[i];
    std::cout<<n<<"\n";
    return n==1116238 ? 0 : 1;
}
