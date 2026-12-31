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

void solve(ll n, ll m, ll k) {
     vector <ll> a(n);
     for (int i = 0; i < n; ++i) cin >> a[i];
     
     ll ini = 1, fin = n*k + 1, sol = n*k + 1;
     while (ini <= fin){
        ll piv = (ini+fin)/2;
        priority_queue<ll> pq;
        ll tot = piv;
        ll mm = m;
        bool flag = true;
        //cout << piv << " ---  ";
        for (int i = 0; i < n; ++i){
            tot -= k;
            pq.push(a[i]);
            while (tot <= 0 && mm > 0 && !pq.empty()){
                tot += pq.top();
                pq.pop();
                mm--;
            }
            if (tot <= 0){
                flag = false;
                break;
            }

            //cout << i << " " << mm << " " << tot << "\n";
        }
        if (flag){
            sol = piv;
            fin = piv-1;
        }
        else{
            ini = piv+1;
        }
     }
     cout << sol << "\n";
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    
    ll n, m, k;
    while (cin >> n >> m >> k) solve(n, m, k);

    return 0;
}
