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

struct P1{
    int x, y, id;
    bool operator<(const P1& R) const {
        if (x != R.x) return x < R.x;
        return y < R.y;
    }
};

struct P2{
    int x, y, id;
    bool operator<(const P2& R) const {
        if (x != R.x) return x > R.x;
        return y > R.y;
    }
};

struct P3{
    int x, y, id;
    bool operator<(const P3& R) const {
        if (y != R.y) return y < R.y;
        return x > R.x;
    }
};

struct P4{
    int x, y, id;
    bool operator<(const P4& R) const {
        if (y != R.y) return y > R.y;
        return x < R.x;
    }
};

void solve(int n) {
    vector <P1> v1(n*4);
    vector <P2> v2(n*4);
    vector <P3> v3(n*4);
    vector <P4> v4(n*4);
    for (int i = 0; i < 4*n; ++i){
         cin >> v1[i].x >> v1[i].y;
         v1[i].id = i;
         v2[i] = {v1[i].x, v1[i].y, v1[i].id};
         v3[i] = {v1[i].x, v1[i].y, v1[i].id};
         v4[i] = {v1[i].x, v1[i].y, v1[i].id};
    }

    sort (all(v1));
    sort (all(v2));
    sort (all(v3));
    sort (all(v4));

    vector <bool> mar(4*n, false);
    int p1 =0, p2 = 0, p3 = 0, p4 = 0;
    for (int i = 0; i < n-1; ++i){
        while (mar[v1[p1].id] != false) p1++;
        while (mar[v2[p2].id] != false) p2++;
        while (mar[v3[p3].id] != false) p3++;
        while (mar[v4[p4].id] != false) p4++;

        mar[v1[p1].id] = mar[v2[p2].id] = mar[v3[p3].id] = mar[v4[p4].id] = true; 
        p1++, p2++, p3++, p4++;
    }

    vector <pii> v(4);
    for (int i = 0; i < 4; ++i){
        while (mar[v1[p1].id] != false) p1++;
        v[i] = {v1[p1].x, v1[p1].y};
        p1++;
    }

    ll xx1 = (v[1].first-v[0].first);
    ll xx2 = (v[2].first-v[0].first);
    ll yy1 = (v[1].second-v[0].second);
    ll yy2 = (v[2].second-v[0].second);
    cout <<  abs(xx1*yy2 - xx2 * yy1) << "\n"; 
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    while (cin >> n) solve(n);

    return 0;
}
