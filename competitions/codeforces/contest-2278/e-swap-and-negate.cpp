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

void solve() {
    int n;
    cin >> n;
    vector<int> a, b;
    ll sol = 0;
    for (int i = 0; i < n; i++) {
        int x;cin >> x;
        if (i%2 == 0){
            a.push_back(x);
        }
        else{
            b.push_back(x);
        }
        sol += x;
    }

    sort(all(a));
    sort(all(b));

    for (int i = 0; i < min(sz(a), sz(b)); i++) {
        if (a[i] + b[i] <= 0) 
            sol  = sol - 2ll * (a[i] + b[i]);
        else
            break;
    }

    cout << sol << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t = 1;
    cin >> t;
    while (t--) solve();

    return 0;
}
