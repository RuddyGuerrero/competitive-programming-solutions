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

void solve(int n, int m) {
    string s; cin >> s;
    //cout << n << " " << " " << s << "\n";
    vector <int> a(n+15, 0);
    int sol = 0;
    for (int i = 0; i < n; ++i){
        if (i > 0)
            a[i] += a[i-1];
        //cout << a[i-1] << " " << a[i] << " ";
        if (s[i] == '.' && a[i]%2 == 0){
            a[i]++;
            //cout << i << " " << a[i] << "----\n";
            sol += 1;
            a[min(n, i+m)]--;
            //cout << i << " " << i+m << "\n";
        }
        if (s[i] == 'I' && a[i]%2 == 1){
            a[i]++;
            sol += 1;
            a[min(n, i+m)]--;
        }
    }
    cout << sol << "\n";
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    cin >> n >> m;
    while (n!=0&& m!=0){ solve(n, m);cin >> n >> m;}

    return 0;
}
