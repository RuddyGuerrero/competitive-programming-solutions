# import sys
# from collections import deque            # queue: append / popleft, both O(1)
from collections import defaultdict      # dict with a default value for missing keys
# from collections import Counter          # counts occurrences: Counter(a)[x]
# from heapq import heappush, heappop      # min-heap on a plain list, O(log n)
# input = sys.stdin.readline


def solve():
    with open("everybody_codes_e2026_q04_p3.txt", "r") as f:
        lines = [ line.split() for line in f.read().split("\n")]
    
    
    competition = []
    for line in lines:
        ide = int(line[0].split("=")[1])
        quest = int(line[1].split("=")[1])
        part = int(line[2].split("=")[1])
        time = int(line[3].split("=")[1])
        competition.append((ide, quest, part, time))
    
    competition.sort(key=lambda x: (x[0], x[1], x[2]))
    competition_ok = []
    parts = defaultdict(int)
    for ide, quest, part, time in competition:
        parts[(ide, quest)] += time
        competition_ok.append((ide, quest, part, parts[(ide, quest)]))
    
    competition_ok.sort(key=lambda x: (x[-1]))
    points = {}
    sum_points = defaultdict(int)
    p = defaultdict(int)
    for ide, quest, part, time in competition_ok:
        if (quest, part) not in points:
            points[(quest, part)] = [time, part * 50]
            
        if points[(quest, part)][0] < time:
           points[(quest, part)][1] = max(0, points[(quest, part)][1] - p[(quest, part)])
           points[(quest, part)][0] = time
           p[(quest, part)] = 0
        
        p[(quest, part)] += 1
    
        sum_points[ide] += points[(quest, part)][1] 
    
    a = list(sum_points.values())
    a.sort(reverse=True)
    sol, rank = 0, 0
    for i, pts in enumerate(a):
        if i == 0 or pts != a[i-1]:
            rank = i + 1
        sol += rank * pts
    print(sol)
        
        

t = 1
# t = int(input())
for _ in range(t):
    solve()
