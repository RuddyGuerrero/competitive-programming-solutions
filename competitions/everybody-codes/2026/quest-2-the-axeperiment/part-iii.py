from collections import deque

with open("everybody_codes_e2026_q02_p3.txt", "r") as ftx:
    lines = [line.split() for line in ftx.read().split("\n")]

sol = 0
for line in lines:
    s = set()
    g = {}
    con = [0] * 10
    for i in range(1, 10):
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
    q = deque()
    for ele in s:
        if con[ele] == 0:
           q.append(ele)
   
    assert len(q) == 1 
    
    while q:
        nod = q.popleft()
        num = num * 10 + nod
        for newn in g[nod]:
            con[newn] -= 1
            if con[newn] == 0:
                q.append(newn)
                
    sol += num
print(sol)
    
