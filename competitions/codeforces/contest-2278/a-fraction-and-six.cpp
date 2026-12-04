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
    int n, m;
    cin >> n >> m;
    string s1, s2;
    cin >> s1 >> s2;
    vector <int> a(27, 0);
    
    for (int i = 0; i < n; ++i)
        a[s1[i]-'a']++;
    for (int i = 0; i < m; ++i)
        a[s2[i]-'a']--;
    bool ok = true;
    for (int i = 0; i < 26; ++i) {
        if (i == 's'-'a' || i == 'i'-'a' || i == 'x'-'a') continue;
        if (a[i] != 0) {
            ok = false;
            break;
        }
    }
    if (a['s'-'a'] == 1 && a['i'-'a'] == 1 && a['x'-'a'] == 1 && ok)
        cout << "YES\n";
    else
        cout << "NO\n";
    
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t = 1;
    cin >> t;
    while (t--) solve();

    return 0;
}
