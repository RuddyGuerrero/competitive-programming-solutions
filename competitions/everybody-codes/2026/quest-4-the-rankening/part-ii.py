# import sys
# from collections import deque            # queue: append / popleft, both O(1)
from collections import defaultdict      # dict with a default value for missing keys
# from collections import Counter          # counts occurrences: Counter(a)[x]
# from heapq import heappush, heappop      # min-heap on a plain list, O(log n)
# input = sys.stdin.readline


def solve():
    with open("everybody_codes_e2026_q04_p2.txt", "r") as f:
        lines = [ line.split() for line in f.read().split("\n")]
    
    d_time = defaultdict(int)
    d_part = defaultdict(int)
    s = set()
    for line in lines:
        ide = int(line[0].split("=")[1])
        quest = int(line[1].split("=")[1])
        part = int(line[2].split("=")[1])
        time = int(line[3].split("=")[1])
        
        d_time[ide] += time
        d_part[ide] += 1
        s.add(ide)
    
    a = []
    for ide in s:
        a.append([d_part[ide], d_time[ide], ide])
        
    a.sort(key=lambda x: (-x[0], x[1]))
    
    sol = sum([(i+1) * a[i][1] for i in range(len(a))])
    print(sol)
        
        

t = 1
# t = int(input())
for _ in range(t):
    solve()
