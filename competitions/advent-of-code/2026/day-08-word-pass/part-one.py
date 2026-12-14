# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 05:59:28 2026

@author: Jossy&Ruddy
"""

def solve():
    
    ftx = open("input.in", "r")
    line = ftx.readline().strip().split()
    seed = line[-1]
    line = ftx.readline().strip().split()
    start = int(line[-1])
    line = ftx.readline().strip().split()
    length = int(line[-1])
    ftx.close()
    
    pos = 0
    cant = 1
    while len(seed) <= start + length:
        
        seed = seed + seed[pos : pos+cant][::-1]
        pos = pos + 1
        cant = cant + 1
        
    print(seed[start-1:start+length-1])
    
    
if __name__ == "__main__":
    solve()     
    
    