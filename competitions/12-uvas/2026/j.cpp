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
    //vector <int> a(n);
    //for (int i = 0; i < n; ++i) cin >> a[n-i-1];

    vector <int> dp(51, 0);
    int a; 
    for (int i = 0; i < n; ++i){
        cin >> a;
         if (a == 0){
            dp[(i+1)%51] = max(dp[(i+ 1)%51], dp[i%51]);
         }
         else{
            
            dp[(i+1)%51] = max(dp[(i+1)%51], dp[i%51]);
            dp[min(n, i+a)%51] = max(dp[min(n, i+a)%51], dp[i%51] + a);
         }
          dp[i%51] = 0;
    }
    cout << dp[n%51] << "\n";

}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    while (n){solve(n); cin >> n;}

    return 0;
}
