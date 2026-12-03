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
    vector<string> a;
    string s;
    while (cin >> s) {
        a.push_back(s);
    }

    int n = sz(a);
    int m = sz(a[0]);
    int ans = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            for (int k = 1; k < max(n, m); k++) {
                 for (int d = 0; d < max(m, n); d++) {
                     
                    int x1 = i, y1 = j;
                    int x2 = i+d, y2 = j + k;
                    int x3 = i+k+d, y3 = j+k-d;
                    int x4 = i+k, y4 = j-d;
                    if (x2 < 0 || x2 >= n || y2 < 0 || y2 >= m) continue;
                    if (x3 < 0 || x3 >= n || y3 < 0 || y3 >= m) continue;
                    if (x4 < 0 || x4 >= n || y4 < 0 || y4 >= m) continue; 
                     if (a[x1][y1] == '#' && a[x2][y2] == '#' && a[x3][y3] == '#' && a[x4][y4] == '#') {
                         ans++;
                     }
                 }
            }
        }
    }
    cout << ans << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    solve();

    return 0;
}
