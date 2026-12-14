with open("everybody_codes_e2026_q02_p1.txt", "r") as ftx:
    lines = [line.split() for line in ftx.read().split("\n")]

sol = 0
for line in lines:
    s = set()
    g = {}
    con = [0] * 6
    for i in range(1, 6):
        g[i] = []
    for exp in line:
        if ">" in exp:
            l = exp.split(">")
            g[int(l[0])].append(int(l[1]))
            con[int(l[1])] += 1
        else:
            l = exp.split("<")
            g[int(l[1])].append(int(l[0]))
            con[int(l[0])] += 1
        s.add(int(l[0]))
        s.add(int(l[1]))
   
    num = 0
    for i in range(1, 6):
        for j in range(1, 6):
            if con[j] == 0:
                dig = j
                break 
        con[dig] = -1
        num = num * 10 + dig
        for ele in g[dig]:
            con[ele] -= 1
   
    sol += num
print(sol)
    
