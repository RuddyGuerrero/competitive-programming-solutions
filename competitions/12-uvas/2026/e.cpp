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
      map <int, int> m;
      int sol = n;
      for (int i = 0; i < n; ++i){
         cin >> a[i];
         if (m.count(a[i]-i-1))
          m[a[i]-i-1]++;
         else
          m[a[i]-i-1] = 1;
        sol = min(sol, n-m[a[i]-i-1]);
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
