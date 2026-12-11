# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 06:10:34 2026

@author: Jossy&Ruddy
"""

from collections import deque

def add_need_between(need_between, a, b, c):
    if a not in need_between:
        need_between[a] = []
    if b not in need_between:
        need_between[b] = []
    if c not in need_between:
        need_between[c] = []
    
    need_between[a].append([a, b, c])
    need_between[b].append([a, b, c])
    need_between[c].append([a, b, c])
    
    return need_between

def add_need_from(need_from, a, b, x, y):
    if a not in need_from:
        need_from[a] = []
    if b not in need_from:
        need_from[b] = []
    
    need_from[a].append([b, -x, -y])
    need_from[b].append([a, x, y])
    
    return need_from

def find(g, p, need_between, need_from, a):
    q = deque([a])
    while len(q) > 0:
        a = q.popleft()
                 
        if a in need_from:
            for ele in need_from[a]:
                b = ele[0]
                x = ele[1]
                y = ele[2]
                if a  in p and b not in p:
                    p[b] = [p[a][0]+x, p[a][1]+y]
                    q.append(b)
                    
        if a in need_between:              
           for ele in need_between[a]:
               m, b, c = ele
               if m in p and b in p and c not in p:
                   p[c] = [2*p[m][0]-p[b][0], 2*p[m][1]-p[b][1]]
                   q.append(c)
               if m in p and c in p and b not in p:
                   p[b] = [2*p[m][0]-p[c][0], 2*p[m][1]-p[c][1]]
                   q.append(b)
               if b in p and c in p and m not in p:
                   p[m] = [(p[b][0]+p[c][0])//2, (p[b][1]+p[c][1])//2]
                   q.append(m)
               
    return p
    
def solve():
    
    direction = "first-part.in"
    ftx = open(direction, "r")
    
    g = dict()
    p = dict()
    need_between = dict()
    need_from = dict()
    se = set()
    
    line = ftx.readline()
    while (line != ""):
        line = line.strip().split()
        a = line[0]
        se.add(a)
        if "at" in line:
            x, y = list(map(int, line[-1].split(",")))
            p[a] = [x, y]
            p = find(g, p, need_between, need_from, a)
        elif "from" in  line:
            b = line[4]
            se.add(b)
            x, y = list(map(int, line[2].split(',')))
            need_from = add_need_from(need_from, a, b, x, y)
            p = find(g, p, need_between, need_from, a)
            p = find(g, p, need_between, need_from, b)
        elif "between" in line:
            b, c = line[3], line[5]
            se.add(b)
            se.add(c)
            g[a] = [b, c]
            need_between = add_need_between(need_between, a, b, c)
            p = find(g, p, need_between, need_from, a)
            p = find(g, p, need_between, need_from, b)
            p = find(g, p, need_between, need_from, c)
               
        line = ftx.readline()
    
    print(p["SHOVEL"][0], p["SHOVEL"][1], sep = ",")
    
if __name__ == "__main__":
    solve()