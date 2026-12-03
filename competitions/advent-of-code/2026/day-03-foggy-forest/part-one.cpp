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
            for (int k = 0; k < min(n-i-1, m-j-1); k++) {
                 if (a[i][j] ==  '#' && a[i+k+1][j] == '#' && a[i][j+k+1] == '#' && a[i+k+1][j+k+1] == '#')
                    ans++;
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
