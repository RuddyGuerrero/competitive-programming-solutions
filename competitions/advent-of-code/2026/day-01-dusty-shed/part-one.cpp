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

    map<int, int> mp;
    int n;
    while (cin >> n) {
        mp[n]++;
    }
    vector<pii> ans;
    for (const auto &p : mp) {
        ans.push_back((pii){p.second, p.first});
    }
    sort(all(ans));
    cout << 1ll * ans[sz(ans) - 1].second * ans[sz(ans) - 2].second * ans[sz(ans) - 3].second << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    solve();

    return 0;
}
