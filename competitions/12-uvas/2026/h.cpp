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

void solve(ll n) {
      vector <ll> p7(18), p10(18);
      p7[0] = 1;
      p10[0] = 1;
      for (int i = 1; i < 18; ++i){
        p7[i] = p7[i-1] * 7;
        p10[i] = p10[i-1] * 10;
     }
     string nn = to_string(n);
     ll sol = 0;
     ll tam = sz(nn);
     for (int i = 0; i < sz(nn); ++i){
          ll d = nn[i] - '0';
          if (i != sz(nn)-1){
              sol += d * (tam-i-1) * 8 * p10[tam-i-2];
          }
          if (d > 1){
              sol += (d-2) * p10[tam-i-1];
              sol += n%p10[tam-i-1];
          }
     }
     cout << sol << "\n";
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    ll n;
    cin >> n;
    while (n != 0){solve(n);cin >> n;}

    return 0;
}
