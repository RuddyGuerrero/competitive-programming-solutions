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

    void solve(int m, int n) {
        vector <string> map(n);
        for (int i = 0; i < n; ++i) cin >> map[i];

        queue <pair<pii, pii>> q;
        q.push({{0, 0}, {-1,-1}});
        vector <vector<bool>> mk(n, vector<bool>(m));
        bool flag = true;
    
        int mx[] = {1,-1, 0, 0},
            my[] = {0, 0, 1, -1};
    
        mk[0][0] = true;
        while (!q.empty() && flag){
            int x = q.front().first.first;
            int y = q.front().first.second;
            int ax = q.front().second.first;
            int ay = q.front().second.second;
            q.pop();
            for (int i = 0; i < 4; ++i){
                int nx = mx[i] + x;
                int ny = my[i] + y;

                if (nx < 0 || ny < 0 || nx >= n || ny >= m-1) continue;
                
                if (map[nx][ny] != 'X' || (nx == ax && ny == ay)) continue;

                if (mk[nx][ny]){
                    flag = false;
                    break;
                }

                q.push({{nx, ny},{x, y}});
                mk[nx][ny] = true;
            }
        }

        if (flag) cout << "SEGURO\n";
        else cout << "NO SEGURO\n";
    }

    int main() {
        ios::sync_with_stdio(false);
        cin.tie(nullptr);

        int n, m;
        cin >> n >> m;
        while (n!=0&& m!=0){ solve(n, m); cin >> n >> m;}

        return 0;
    }
