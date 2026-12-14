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
    int n;
    cin >> n;
    string a;
    cin >> a;

    if (n % 2 == 1){
         cout << "NO" << '\n';
    }
    else{
        
    
            bool ok = false;
            for (int i = 1; i < n; i++){
                if (a[i] == a[i-1]) ok = true;
            }
            if (ok) cout << "YES" << '\n';
            else cout << "NO" << '\n';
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
