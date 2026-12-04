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
    string s;
    int sol = 0;
    while (cin >> s) {
        int n = sz(s);
        
        for (int i = 1; i <= n; i++) {
            bool ok = true;
            string t = s.substr(0, i);
            for (int j = 0; j < n; j++) {
                if (s[j] != t[j%i] && s[j] != '?') {
                    if (t[j%i] == '?') {
                        t[j%i] = s[j];
                    } else {
                        ok = false;
                    }
                }
            }
            if (ok) {
                sol += i;
                break;
            }
        }
    }
    cout << sol << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    solve();

    return 0;
}
