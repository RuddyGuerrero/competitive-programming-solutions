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
      for (int i = 0; i < n; ++i){
         cin >> a[i];
      }
      sort (all(a));
         
      ll ini = 1, fin = a[n-1], sol = a[n-1];
      while (ini <= fin){
            ll piv = (ini+fin)/2;

            ll tam = piv;
            for (int i = 0; i < n; ++i)
                if (a[i] <= tam) tam += a[i];

            if (tam >= a[n-1]){
                sol = piv;
                fin = piv-1;
            }
            else{
                ini = piv + 1;
            }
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
