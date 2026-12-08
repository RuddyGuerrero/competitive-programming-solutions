# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 06:14:32 2026

@author: Jossy&Ruddy
"""

def solve():
    
    ftx = open("input.in", "r")
    line = ftx.readline().strip().split()
    seed = line[-1]
    line = ftx.readline().strip().split()
    start = int(line[-1]) + 100000000000000
    line = ftx.readline().strip().split()
    length = int(line[-1])
    
    pos1 = 0
    cant1 = 1
    l = len(seed)
    while l <= start + length:
        l = l + cant1
        cant1 = cant1 + 1
        pos1 = pos1 + 1
    # print(l, cant1, pos1)
    # 100000012392321 14142137 14142136
    start = pos1 + l - start - length
    
    pos = 0
    cant = 1
    while len(seed) <= pos1 + cant1:
        seed = seed + seed[pos : pos+cant][::-1]
        cant = cant + 1
        pos = pos + 1
        # print(len(seed))
        
    print(seed[start: start+length][::-1])
    
if __name__ == "__main__":
    solve()     
    
    