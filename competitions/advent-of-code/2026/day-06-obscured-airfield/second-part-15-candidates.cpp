#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using pii = pair<int, int>;
using vi = vector<int>;
 
#define all(x) (x).begin(), (x).end()
#define sz(x) (int)(x).size()

#ifdef LOCAL
#define dbg(x) cerr << #x << " = " << (x) << '\n'
#else
#define dbg(x)
#endif

const int RAN  = 10001;
const int oo = 1<<30;

int con = 0;
map <int, int> id1, id2;
vector <int> g[RAN];

int gen_id(int nod){
    if (id1.count(nod) == 0){
        con++;
        id1[nod] = con;
        id2[con] = nod;
    }
    return id1[nod];
}

void solve() {
    string s;
    int nod = 0, newn = 0;
    while (cin >> s){
        int p = 0;
        nod = 0;
        
        while (s[p] != '-'){
            nod = nod * 10 + s[p] - '0';
            ++p;
        }
        nod = gen_id(nod);
      
        newn = 0;
        p++;
        while (p  < sz(s)){
            if (s[p] == ','){
                newn = gen_id(newn);
                g[nod].push_back(newn);
                g[newn].push_back(nod);
                newn = 0;
             }
            else{
                newn = newn * 10 + s[p] - '0';
            }
            p++;
        }
        newn = gen_id(newn);
        g[nod].push_back(newn);
        g[newn].push_back(nod);
    }
   
    vector <int> cost(con+1, oo);
    queue <int> q;
    q.push(id1[2026]);
    cost[id1[2026]] = 0;
    while (!q.empty()){
        nod = q.front();
        q.pop();
        for (int i = 0; i < sz(g[nod]); i++){
            newn = g[nod][i];
            if (cost[nod] + 1 < cost[newn]){
                q.push(newn);
                cost[newn] = cost[nod] + 1;
            }
        }
    }
    
    for (int x = -1000; x <= 1000; x++){
        for (int y = -1000; y <= 1000; y++){
            if (abs(x-47) + abs(y-30) == cost[id1[1]] && abs(x-29) + abs(y-59) == cost[id1[2]] && abs(x-56) + abs(y-35) == cost[id1[3]]){
                cout << x << " " << y << "\n";
            }
        }
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    solve();

    return 0;
}
