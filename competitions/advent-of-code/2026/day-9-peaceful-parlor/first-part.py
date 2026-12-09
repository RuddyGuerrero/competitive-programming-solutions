def microseconds_to_print(board, N, M):
    microseconds  = {'|':2, '-':3, 'F':5,'7':7, 'L':11, 'J':13}
    total_time = 0
    for i in range(N):
        for j in range(M):
            if board[i][j] in microseconds:
                total_time += microseconds[board[i][j]] * (1 + i + 1000*j)
    return total_time 

def read_input():
    ftx = open("input.in", "r")
    board = []
    for line in ftx:
        board.append(list(line.strip()))
    ftx.close()
    return board

board = read_input()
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

flag = True
while flag:
    
    flag = False
    for i in range(N):
        for j in range(M):

            if board[i][j] != ".":
                continue
            
            possible = ""
            if (i == 0 or board[i-1][j] not in above) and (j == 0 or board[i][j-1] not in left) and (j < M-1 and board[i][j+1] in right1) and (i < N-1 and board[i+1][j] in below1):
                possible += 'F'
            if (i == 0 or board[i-1][j] not in above) and (j == M-1 or board[i][j+1] not in right) and (j > 0 and board[i][j-1] in left1) and (i  < N-1 and board[i+1][j] in below1):
                possible += '7'
            if (i == N-1 or board[i+1][j] not in below) and (j == 0 or board[i][j-1] not in left) and (j < M-1 and board[i][j+1] in right1) and (i > 0 and board[i-1][j] in above1):
                possible += "L"
            if (i == N-1 or board[i+1][j] not in below) and (j == M-1 or board[i][j+1] not in right) and (j > 0 and board[i][j-1] in left1) and (i > 0 and board[i-1][j] in above1):
                possible += "J"
            if (j == 0 or board[i][j-1] not in left) and (j == M-1 or board[i][j+1] not in right) and (i > 0 and board[i-1][j] in above1) and (i < N-1 and board[i+1][j] in below1):
                possible += "|"
            if (i == 0 or board[i-1][j] not in above) and (i == N-1 or board[i+1][j] not in below) and (j > 0 and board[i][j-1] in left1) and (j < M-1 and board[i][j+1] in right1):
                possible += "-"
                
            if len(possible) == 1:
                board[i][j] = possible
                flag = True

print(microseconds_to_print(board, N, M))
