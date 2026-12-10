from collections import deque
import heapq

def find_dist_to_S (board, N, M):
    dist_to_S = [[1<<30] * M for i in range(N)]
    moves = [(0,1), (0,-1), (1, 0), (-1, 0)]
    q = deque()
    for i in range(N):
        for j in range(M):
            if board[i][j] == 'S':
                dist_to_S[i][j] = 0
                q.append([i, j, 0])

    while len(q) > 0:
        x, y, c = q.popleft()
        for mx, my in moves:
            nx = mx + x
            ny = my + y
            if board[nx][ny] != "#" and dist_to_S[nx][ny] > c + 1:
                dist_to_S[nx][ny] = c + 1
                q.append([nx, ny, c+1])

    return dist_to_S

def bfs(board, dist_to_S, positions, N, M):
    moves = [(0,1), (0,-1), (1, 0), (-1, 0)]
    visit = {positions: 0}
    q = []
    heapq.heappush(q, (0, 0, positions))
    while len(q) > 0:
        dist, c, positions = heapq.heappop(q)
        
        if c > visit[positions]:
            continue
        
        sum_dist = sum([dist_to_S[positions[i]][positions[i+1]] for i in range(0, len(positions), 2)])
        if sum_dist == 0:
            return c
        
        for mx, my in moves:
            new_positions = ()
            dist = 0
            for i in range(0, len(positions), 2):
                x = positions[i]
                y = positions[i+1]
                nx = x + mx
                ny = y + my
                if board[nx][ny] == "#":
                    nx, ny = x, y
                dist = max(dist, dist_to_S[nx][ny])
                new_positions += (nx, ny)
            
            if new_positions not in visit or visit[new_positions] > c+1:
                heapq.heappush(q, (dist+c+1, c+1, new_positions))
                visit[new_positions] = c+1
    print("ERROR")
    return -1

def solve():
    ftx = open("input.in", "r")
    lines = ftx.read()
    boards = [line.split("\n") for line in lines.split("\n\n")]
    sol = 1
    for board in boards:
        N = len(board)
        M = len(board[0])
        positions = ()
        for i in range(N):
            for j in range(M):
                if board[i][j] == '@':
                    positions += (i, j)
        dist_to_S = find_dist_to_S (board, N, M)
        dist = bfs(board, dist_to_S, positions, N, M)
        sol *= dist
    print(sol)

solve()