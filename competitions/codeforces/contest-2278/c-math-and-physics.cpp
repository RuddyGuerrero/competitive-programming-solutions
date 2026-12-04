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
    int n, tot = 0;
    cin >> n;
    vector<int> a(n);
    bool ok = false;
    for (int i = 0; i < n; i++){
        cin >> a[i];
        tot += a[i];
        if (a[i] != 1 && i != 0 and i != n-1)
            ok = true;
    }

    if (ok){
        cout << tot-1 << "\n";
    }    
    else{
        if (a[0] != 1 || a[n-1] != 1)
            cout << tot-(n-1) << "\n";
        else
            cout << -1 << "\n";
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t = 1;
    cin >> t;
    while (t--) solve();

    return 0;
}
