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
    int r, s, p;
    cin >> r >> s >> p;
    if (r >= s && r >= p) {
        for (int i = 0; i < r+s+p; ++i) cout << "P"; 
    } else if (s >= p) {
        for (int i = 0; i < r+s+p; ++i) cout << "R"; 
        
    } else {
        for (int i = 0; i < r+s+p; ++i) cout << "S"; 
    }
    cout << "\n";
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t = 1;
    cin >> t;
    while (t--) solve();

    return 0;
}
