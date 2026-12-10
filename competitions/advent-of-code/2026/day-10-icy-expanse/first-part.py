from collections import deque

def bfs(board, x, y):
    moves = [(0,1), (0,-1), (1, 0), (-1, 0)]
    visit = set((x, y))
    q = deque([(x, y, 0)])
    while len(q) > 0:
        x, y, c = q.popleft()
        if board[x][y] == "S":
            return c
        for mx, my in moves:
            nx = x + mx
            ny = y + my
            if board[nx][ny] != "#" and (nx, ny) not in visit:
                q.append([nx, ny, c+1])
                visit.add((x, y))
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
        dist = 0
        for i in range(N):
            for j in range(M):
                if board[i][j] == '@':
                    dist += bfs(board, i, j)
        sol *= dist
    print(sol)

solve()