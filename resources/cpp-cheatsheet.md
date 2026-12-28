# C++ interview cheat sheet

Write this out by hand once in Week 0; that's the point.

```cpp
#include <bits/stdc++.h>   // fine in practice; in interviews, say you'd include the specific headers
using namespace std;

// vector
vector<int> v(n, 0);  v.push_back(x);  v.back();  v.pop_back();
sort(v.begin(), v.end());                              // ascending
sort(v.begin(), v.end(), greater<int>());              // descending
sort(v.begin(), v.end(), [](auto& a, auto& b){ return a[1] < b[1]; });
auto it = lower_bound(v.begin(), v.end(), x);          // first >= x (sorted)
auto it2 = upper_bound(v.begin(), v.end(), x);         // first >  x
reverse(v.begin(), v.end());  accumulate(v.begin(), v.end(), 0LL);
vector<vector<int>> g(n, vector<int>(m, -1));

// hash map / set
unordered_map<string,int> cnt; cnt[s]++; if (cnt.count(k)) {...}
for (auto& [key, val] : cnt) {...}                     // structured bindings
unordered_set<int> seen; seen.insert(x); seen.erase(x);

// ordered map / set (balanced BST, O(log n))
map<int,int> m; m.lower_bound(k); m.begin()->first; prev(m.end())->first;
set<int> s; s.insert(x); auto lo = s.lower_bound(x);
multiset<int> ms; ms.erase(ms.find(x));                // erase ONE copy

// heaps
priority_queue<int> maxh;
priority_queue<int, vector<int>, greater<int>> minh;
auto cmp = [](const pair<int,int>& a, const pair<int,int>& b){ return a.second > b.second; };
priority_queue<pair<int,int>, vector<pair<int,int>>, decltype(cmp)> pq(cmp);

// stack / queue / deque
stack<int> st; st.push(x); st.top(); st.pop();
queue<int> q;  q.push(x);  q.front(); q.pop();
deque<int> dq; dq.push_front(x); dq.push_back(x); dq.pop_front(); dq.back();

// strings
string s = to_string(42); int k = stoi("42"); s.substr(pos, len); s.find("ab") != string::npos;
isdigit(c); isalpha(c); tolower(c);

// pairs / tuples
pair<int,int> p = {1, 2}; auto [a, b] = p;
tuple<int,int,int> t = {1,2,3}; auto [x, y, z] = t;

// limits & misc
INT_MAX; LLONG_MAX; long long big = 1LL * a * b;  // avoid overflow
iota(v.begin(), v.end(), 0);                       // 0,1,2,...
```

## Patterns worth having in muscle memory

- BFS on a grid with `int dr[]={1,-1,0,0}, dc[]={0,0,1,-1};`
- Union-find with path compression + union by rank
- Dijkstra with `priority_queue<pair<long long,int>, vector<...>, greater<...>>`
- Binary search on the answer: `while (lo < hi) { mid = lo + (hi-lo)/2; if (ok(mid)) hi = mid; else lo = mid+1; }`
- Iterative in-order traversal with an explicit stack
