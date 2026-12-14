from collections import deque
import heapq

RECURSIVE = {}
MUNDAME = {}
DIST = {}
N = None
M = None

def bfs(grid, x, y):
    q = deque([(0, x, y)])
    sol = {}
    while len(q) > 0:
        cost, x, y = q.popleft()
        sol[(x, y)] = cost
        for mx, my in [[1, 0], [-1, 0], [0, 1], [0, -1]]:
            nx, ny = x + mx, y + my
            if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]):
                if (nx, ny) not in sol and grid[nx][ny] == '.':
                    q.append((cost + 1, nx, ny))
    return sol

memorization = {}
def solve(name, depth, start, end):
        
    if depth == 0:
        if (start, end) in DIST[name]:
            memorization[(name, depth, start, end)] = DIST[name][(start, end)]
        else:
            memorization[(name, depth, start, end)] = None
        
    if (name, depth, start, end) in memorization:
        return memorization[(name, depth, start, end)]
    
    q = []
    for i in range(N):
        if start == 0:
            heapq.heappush(q, (0, i, 0, start))
        elif start == 1:
            heapq.heappush(q, (0, N-1, i, start))
        elif start == 2:
            heapq.heappush(q, (0, i, M-1, start))
        elif start == 3:
            heapq.heappush(q, (0, 0, i, start))
        else:
            assert False
            
    ends = set()
    for i in range(N):
        if end == 0:
            ends.add((i, 0, end))
        elif end == 1:
            ends.add((N-1, i, end))
        elif end == 2:
            ends.add((i, M-1, end))
        elif end == 3:
            ends.add((0, i, end))
        else:
            assert False
            
    mar = set()
    grid = RECURSIVE[name]
    while len(q) > 0:
        dist, x, y, s = heapq.heappop(q)
        
        if (x, y, s) in mar:
            continue
        mar.add((x, y, s))
        
        if (x, y, s) in ends:
            memorization[(name, depth, start, end)] = dist
            return dist
        
        sig = grid[x][y]
        for new_s in range(4):
            if s != new_s:
                cost = solve(sig, depth-1, s, new_s)
                if cost is not None:
                    heapq.heappush(q, (dist + cost, x, y, new_s))
        
        if s == 0 and y-1 >= 0:
            heapq.heappush(q, (dist + 1, x, y-1, 2))
        elif s == 1 and x+1 < N:
            heapq.heappush(q, (dist + 1, x+1, y, 3))
        elif s == 2 and y+1 < M:
            heapq.heappush(q, (dist + 1, x, y+1, 0))
        elif s == 3 and x-1 >= 0:
            heapq.heappush(q, (dist + 1, x-1, y, 1))

    memorization[(name, depth, start, end)] = None
    return None  

def read():
    with open("input.in", "r") as ftx:
        rooms = ftx.read().split("\n\n\n")
    
    global N, M
    for room in rooms:
        name, recursive, mundame  = room.split("\n\n")
        name = name.split('"')[1]
        recursive = [list(line) for line in recursive.split("\n")]
        mundame = [list(line) for line in mundame.split("\n")]
        
        RECURSIVE[name] = recursive
        MUNDAME[name] = mundame
        N, M = len(recursive), len(recursive[0])
        need = []
        
        for i in range(N):
            if mundame[i][0] == ".":
                need.append((0, i, 0))
            if mundame[i][M-1] == '.':
                need.append((2, i,M-1))
        for i in range(M):
            if mundame[0][i] == ".":
                need.append((3, 0, i))
            if mundame[N-1][i] == '.':
                need.append((1, N-1, i))
        
        assert len(need) == 4
        
        DIST[name] = {}
        for i in range(len(need)):
            for j in range(i+1, 4):
                dist = bfs(mundame, need[i][1], need[i][2])
                dist_to_y = None
                if (need[j][1], need[j][2]) in dist:
                    dist_to_y = dist[(need[j][1], need[j][2])]
                    # print(f"Distance in {name} to i{need[i][0]} ({need[i][1]},{need[i][2]}) to j{need[j][0]} ({need[j][1]},{need[j][2]}) is {dist_to_y}")
                    DIST[name][(need[i][0], need[j][0])] = dist_to_y
                    DIST[name][(need[j][0], need[i][0])] = dist_to_y
        # print(DIST)
        
    sol = solve('T', 9, 0, 2)
    print(sol)       
       
        
read()