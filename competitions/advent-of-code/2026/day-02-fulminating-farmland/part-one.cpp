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
   char a[] = {'r', 'o', 'y', 'g', 'b', 'v'};
   string s; cin >> s;
   int sol = 0, p = 0, n = sz(s);
   for (int i = 0; i < n; i++) {
        do {
            p = (p + 1) % 6;
            sol++;
        } while (s[i] != a[p]);
   }
   cout << sol << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    solve();

    return 0;
}
