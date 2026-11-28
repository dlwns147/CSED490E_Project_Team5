#include <iostream>
#include <vector>
using namespace std;
int main() {
    int L,R,M; if(!(cin>>L>>R>>M)) return 1;
    vector<int> usedL(L),usedR(R);
    vector<pair<int,int>> ans;
    while(M--) {
        int a,b; cin>>a>>b;
        if(!usedL[a]&&!usedR[b]) {usedL[a]=usedR[b]=1;ans.push_back({a,b});}
    }
    cout<<ans.size()<<"\n";
    for(auto [a,b]:ans) cout<<a<<" "<<b<<"\n";
}
