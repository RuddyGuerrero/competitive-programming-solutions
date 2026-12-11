import sys
sys.setrecursionlimit(100000)


def microseconds_to_print(board, N, M):
    microseconds  = {'|':2, '-':3, 'F':5,'7':7, 'L':11, 'J':13}
    total_time = 0
    for i in range(N):
        for j in range(M):
            mul = microseconds[board[i][j]] if board[i][j] in microseconds else 0
            total_time += mul * (1 + i + 1000*j)
            
    return total_time 

ftx = open("input.in", "r")
board = []
line = ftx.readline().strip()
while line  != "":
    board.append(list(line))
    line = ftx.readline().strip()
ftx.close()

N = len(board)
M = len(board[0])

above1 = ".|7F"
below1 = ".|LJ"
left1 = ".-FL"
right1 = ".-7J"

above = "|7F"
below = "|LJ"
left = "-FL"
right = "-7J"

CAN = 0
for ele in board:
    for e in ele:
        if e != "#":
            CAN += 1

def next_i_j (i, j):
    ni = i + (j+1)//M
    nj = (j + 1) % M
    return ni, nj

def move(board, i, j, ai, aj):
    
    if i == ai+1:
        if board[i][j] == "|":
            return i+1, j
        elif board[i][j] == "L":
            return i, j+1 
        elif board[i][j] == 'J':
            return i, j-1
        elif board[i][j] == '.':
            return -1, -1
        else:
            return -2, -2
    elif i == ai-1:
        if board[i][j] == "|":
            return i-1, j 
        elif board[i][j] == "7":
            return i, j-1 
        elif board[i][j] == 'F':
            return i, j+1
        elif board[i][j] == '.':
            return -1, -1
        else:
            return -2, -2
    elif j == aj+1:
        if board[i][j] == "-":
            return i, j+1
        elif board[i][j] == 'J':
            return i-1, j
        elif board[i][j] == '7':
            return i+1, j
        elif board[i][j] == '.':
            return -1, -1
        else:
            return -2, -2
    elif j == aj-1:
        if board[i][j] == "-":
            return i, j-1
        elif board[i][j] == "L":
            return i-1, j
        elif board[i][j] == 'F':
            return i+1, j
        elif board[i][j] == '.':
            return -1, -1
        else:
            return -2, -2
    else:
        assert(True)

def is_ok(board, i, j):
    can = CAN
 
    if board[i][j] in "-7J":
        ai = i
        aj = j-1
    elif board[i][j] in '|L':
        ai = i-1
        aj = j
    elif board[i][j] in 'F':
        ai = i
        aj = j+1
    else:
       return -1
        
    
    mar = [[True] * M for i in range(N)]
    con = 1
    mar[ai][aj] = False
    while mar[i][j]:
        mar[i][j] = False
        con+=1
        ni, nj = move(board, i, j, ai, aj)
        ai, aj = i, j
        i, j = ni, nj
        if ni < 0:
            break
    if i == -1:
        return -1
    if con == can:
        return 1
    else:
        return -2


def backtracking (board, i, j):
    
    if i == N:
        if is_ok(board, 0, 1) == 1:
            return microseconds_to_print(board, N, M)
        return -1
    
    if board[i][j] != '.':
        ni, nj = next_i_j(i, j)
        return backtracking (board, ni, nj)
    
    pos = ""
    if (i == 0 or board[i-1][j] not in above) and (j == 0 or board[i][j-1] not in left) and (j < M-1 and board[i][j+1] in right1) and (i < N-1 and board[i+1][j] in below1):
        pos += 'F'
    if (i == 0 or board[i-1][j] not in above) and (j == M-1 or board[i][j+1] not in right) and (j > 0 and board[i][j-1] in left1) and (i  < N-1 and board[i+1][j] in below1):
        pos += '7'
    if (i == N-1 or board[i+1][j] not in below) and (j == 0 or board[i][j-1] not in left) and (j < M-1 and board[i][j+1] in right1) and (i > 0 and board[i-1][j] in above1):
        pos += "L"
    if (i == N-1 or board[i+1][j] not in below) and (j == M-1 or board[i][j+1] not in right) and (j > 0 and board[i][j-1] in left1) and (i > 0 and board[i-1][j] in above1):
        pos += "J"
    if (j == 0 or board[i][j-1] not in left) and (j == M-1 or board[i][j+1] not in right) and (i > 0 and board[i-1][j] in above1) and (i < N-1 and board[i+1][j] in below1):
        pos += "|"
    if (i == 0 or board[i-1][j] not in above) and (i == N-1 or board[i+1][j] not in below) and (j > 0 and board[i][j-1] in left1) and (j < M-1 and board[i][j+1] in right1):
        pos += "-"
    
    if pos == "":
        return -1
    
    for e in pos:
        
        board_copy = [row[:] for row in board]
        
        board[i][j] = e
    
        x = i
        y = j
        
        flag = True
        conn = 0
        fixed = [[i, j]]
        while flag:
            
            mlen = 10
            xx = x
            yy = y
            flag = False
            conn = 0
            for i in range(N):
                for j in range(M):
                    
                    if board[i][j] != ".":
                        continue          
                    
                    conn += 1
                    pos2 = ""
                    if (j == 0 or board[i][j-1] not in left) and (j == M-1 or board[i][j+1] not in right) and (i > 0 and board[i-1][j] in above1) and (i < N-1 and board[i+1][j] in below1):
                        pos2 += "|"
                    if (i == 0 or board[i-1][j] not in above) and (i == N-1 or board[i+1][j] not in below) and (j > 0 and board[i][j-1] in left1) and (j < M-1 and board[i][j+1] in right1):
                        pos2 += "-"
                    if (i == 0 or board[i-1][j] not in above) and (j == 0 or board[i][j-1] not in left) and (j < M-1 and board[i][j+1] in right1) and (i < N-1 and board[i+1][j] in below1):
                        pos2 += 'F'
                    if (i == 0 or board[i-1][j] not in above) and (j == M-1 or board[i][j+1] not in right) and (j > 0 and board[i][j-1] in left1) and (i  < N-1 and board[i+1][j] in below1):
                        pos2 += '7'
                    if (i == N-1 or board[i+1][j] not in below) and (j == 0 or board[i][j-1] not in left) and (j < M-1 and board[i][j+1] in right1) and (i > 0 and board[i-1][j] in above1):
                        pos2 += "L"
                    if (i == N-1 or board[i+1][j] not in below) and (j == M-1 or board[i][j+1] not in right) and (j > 0 and board[i][j-1] in left1) and (i > 0 and board[i-1][j] in above1):
                        pos2 += "J"
                        
                    if len(pos2) == 1:
                        board[i][j] = pos2
                        fixed.append([i, j])
                        flag = True
                    elif len(pos2) < mlen:
                         mlen = len(pos2)
                         xx = i
                         yy = j
        
        ni = xx
        nj = yy
     
        i = x
        j = y
        
        res = -1
        OK = True
        for pi, pj in fixed:
            if is_ok(board, pi, pj) == -2:
                OK = False
        if OK: 
            res = backtracking (board, ni, nj)
        
        board = [row[:] for row in board_copy]
        
        if res != -1:
            return res

    return -1

resultado = backtracking(board, 0, 0)

print(resultado)