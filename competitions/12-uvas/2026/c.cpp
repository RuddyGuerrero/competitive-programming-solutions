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

void solve(int n) {
      vector <ll> a(n);
      ll ma = -1;
      ll sol = 0;
      for (int i = 0; i < n; ++i){
         cin >> a[i];
         if (i > 1)
            sol = max(sol, ma+a[i]);
         //cout << a[i] << " " << ma << "\n";
         if (i > 0)
          ma = max(ma, a[i-1]);
      }
      cout << sol << "\n";
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    while (n){
        solve(n);
        cin >> n;
    }

    return 0;
}
