// Independent direct exhaustion. No SAT, no third-party library.
#include <array>
#include <algorithm>
#include <vector>
#include <iostream>
#include <cstdint>
#include <bit>
using namespace std;
int main(){
  const int n=7;int id[7][7]={};vector<pair<int,int>> E;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){id[i][j]=id[j][i]=E.size();E.emplace_back(i,j);}
  vector<int> triples,quad;
  for(int i=0;i<128;i++){if(popcount((unsigned)i)==3)triples.push_back(i);if(popcount((unsigned)i)==4)quad.push_back(i);}
  auto covered=[&](int m){uint64_t c=0;for(unsigned k=0;k<triples.size();k++)if((m&triples[k])==triples[k])c|=1ULL<<k;return c;};
  vector<uint64_t> uv(128);for(int i=0;i<128;i++)uv[i]=covered(i);
  vector<uint64_t> five;
  for(int a=0;a<35;a++)for(int b=0;b<a;b++)for(int c=0;c<b;c++)for(int d=0;d<c;d++)for(int e=0;e<d;e++)
     five.push_back(uv[quad[a]]|uv[quad[b]]|uv[quad[c]]|uv[quad[d]]|uv[quad[e]]);
  const uint64_t ALL=(1ULL<<35)-1;int count=0,reps=0,works=0,maxcov=0;vector<char> seen(1<<21);
  for(int h=0;h<(1<<21);h++){
    if(seen[h])continue;
    int N[7];for(int i=0;i<7;i++)N[i]=1<<i;
    int x=h;while(x){int k=countr_zero((unsigned)x);x&=x-1;auto [a,b]=E[k];N[a]|=1<<b;N[b]|=1<<a;}
    uint64_t cv=0;bool ok=true;for(int i=0;i<7;i++){if(popcount((unsigned)N[i])<3)ok=false;cv|=uv[127^N[i]];}
    if(!ok || popcount(cv)<15)continue;
    array<int,7>P={0,1,2,3,4,5,6};int orbit=0;
    do{int y=0;int t=h;while(t){int k=countr_zero((unsigned)t);t&=t-1;auto [a,b]=E[k];y|=1<<id[P[a]][P[b]];}if(!seen[y])seen[y]=1,orbit++;}while(next_permutation(P.begin(),P.end()));
    count+=orbit;reps++;
    bool found=false;
    for(auto z:five){int v=popcount(z|cv);maxcov=max(v,maxcov);if((z|cv)==ALL){found=true;break;}}
    if(found)works+=orbit;
  }
  cout<<"five-external-families "<<five.size()<<"\ncandidate-labeled "<<count<<"\niso-representatives "<<reps<<"\nmax-triples-covered "<<maxcov<<"\nfeasible-labeled "<<works<<"\n";
}
