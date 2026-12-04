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
    vector<int> a(n);
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }

    int ma = *max_element(all(a));
    int mi = *min_element(all(a));
    sort(all(a));

    ll sol1 = 0, sol2 = ma-mi;
    int x = a[0], p = 0;
    while (p < n){
        while (p < n && a[p] == x) p++;
        int di = a[p] - x;
        sol1 += 1ll * di * min(p, n-p);
        x = a[p];
    }
    cout << sol1 << " " << sol2 << "\n";
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t = 1;
    cin >> t;
    while (t--) solve();

    return 0;
}
