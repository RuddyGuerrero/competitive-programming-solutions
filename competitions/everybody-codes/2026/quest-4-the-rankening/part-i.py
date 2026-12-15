# import sys
# from collections import deque            # queue: append / popleft, both O(1)
from collections import defaultdict      # dict with a default value for missing keys
# from collections import Counter          # counts occurrences: Counter(a)[x]
# from heapq import heappush, heappop      # min-heap on a plain list, O(log n)
# input = sys.stdin.readline


def solve():
    with open("everybody_codes_e2026_q04_p2.txt", "r") as f:
        lines = [ line.split() for line in f.read().split("\n")]
    
    d = defaultdict(int)
    for line in lines:
        ide = int(line[0].split("=")[1])
        quest = int(line[1].split("=")[1])
        part = int(line[2].split("=")[1])
        time = int(line[3].split("=")[1])
        
        d[ide] += time
    
    a = []
    for ide, time in d.items():
        a.append([time, ide])
        
    a.sort(key=lambda x: x[0])
    
    sol = sum([(i+1) * a[i][0] for i in range(len(a))])
    print(sol)
        
        

t = 1
# t = int(input())
for _ in range(t):
    solve()
