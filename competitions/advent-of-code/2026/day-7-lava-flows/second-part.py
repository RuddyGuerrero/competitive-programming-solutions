# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 06:10:34 2026
"""

import numpy as np

def solve_equation(X):
    
    A = np.array([fila[:-1] for fila in X], float)
    B = np.array([fila[-1] for fila in X], float)
    sol = np.linalg.lstsq(A, B, rcond=None)[0]
    
    return sol 

def solve():
    
    direction = "first-part.in"
    ftx = open(direction, "r")
    
    g = dict()
    se = set()
    
    line = ftx.readline()
    lines = []
    ids = {}
    con = 0
    while (line != ""):
        lines.append(line)
        line = line.strip().split()
        a = line[0]
        if a not in ids:
            ids[a] = con
            con+=1
      
        if "at" in line:
            x, y = list(map(int, line[-1].split(",")))
            
        elif "from" in  line:
            b = line[4]
            se.add(b)
            x, y = list(map(int, line[2].split(',')))
            if b not in ids:
                ids[b] = con
                con+=1
           
        elif "between" in line:
            b, c = line[3], line[5]
            se.add(b)
            se.add(c)
            if b not in ids:
                ids[b] = con
                con+=1
            if c not in ids:
                 ids[c] = con
                 con+=1
            
        line = ftx.readline()
    ftx.close()
    
    A = []
    B = []
    for line in lines:
        line = line.strip().split()
        a = line[0]
        ecux = [0] * (con+1)
        ecuy = [0] * (con+1)
        if "at" in line:
            x, y = list(map(int, line[-1].split(",")))
            ecux[ids[a]]  = 1
            ecux[-1] =  x
            ecuy = ecux[:]
            ecuy[-1] = y
            
        elif "from" in  line:
            b = line[4]
            se.add(b)
            x, y = list(map(int, line[2].split(',')))
            
            ecux[ids[a]]  = 1
            ecux[ids[b]]  = -1
            ecux[-1] =  x
            ecuy = ecux[:]
            ecuy[-1] = y
            
        elif "between" in line:
            b, c = line[3], line[5]
            se.add(b)
            se.add(c)
            g[a] = [b, c]
            
            ecux[ids[a]]  = 2
            ecux[ids[b]]  = -1
            ecux[ids[c]]  = -1   
            ecux[-1] = 0
            ecuy = ecux[:]
            
        A.append(ecux)
        B.append(ecuy)

    sol_x = solve_ecuation (A)
    sol_y = solve_ecuation (B)
    
    print(round(sol_x[ids["X"]]), round(sol_y[ids["X"]]), sep = ",")
    
if __name__ == "__main__":
    solve()
        
    