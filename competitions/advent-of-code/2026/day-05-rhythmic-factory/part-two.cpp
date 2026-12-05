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



int op(int n, string s){
    if (s == "[bksp]") {
        n /= 10;
    }
    else if (s == "[oct]"){
        int aux = n, octal = 0, mul = 1;
        while (aux > 0){
            int rest = aux % 8;
            aux /= 8;
            octal += rest * mul;
            mul *= 10;
        }
        n = octal;
    }
    else if (sz(s) == 6){
        int a = s[1] - '0';
        int b = s[4] - '0';
        if (n == 0 && a == 0){
            n = b;
        }
        else{
            int aux = n, nn = 0, mul = 1;
            while (aux > 0){
                int res = aux % 10;
                aux /=10;
                if (res == a) nn = nn + b * mul;
                else nn = nn + res * mul;
                mul *= 10;
            }
            n = nn;
        }
    }
    else if (sz(s) == 4){
        int a = s[2] - '0';
        if (s[1] == '*') n *= a;
        if (s[1] == '/' and a != 0) n /= a;
    } else if (sz(s) == 3){
        int a = s[1] - '0';
        n = n * 10 + a;
    }
    return n;
}

void solve() {
    vector <string> v;
    string s;
    while (cin >> s) v.push_back(s);

    set <int> se;
    se.insert(0);
    while(true){
        set <int> aux;
        for (int i = 0; i < sz(v); i++){
            for (auto x : se) {
                int newn = op(x, v[i]);
                if (newn < 10000)
                    aux.insert(newn);
                aux.insert(x);
            }
        }
        if (se == aux) break;
        for (auto x : aux) se.insert (x);
    }

    ll sol = 0;
    for (auto x : se) sol += x;
    cout << sol << "\n";
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    solve();

    return 0;
}
