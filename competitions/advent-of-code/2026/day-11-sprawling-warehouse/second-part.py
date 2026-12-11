def apply_instruction(acc, instruction):
    if instruction[0] == "acc":
        acc -= int(instruction[2])
    else:
        acc = int(instruction[0]) - acc
    return acc

def compact(l):
    l.sort()
    l_comp = [l[0]]
    N = len(l)
    for i in range(N):
        if l_comp[-1][0] <= l[i][0] <= l_comp[-1][1]+1:
            l_comp[-1][1] = max(l_comp[-1][1], l[i][1])
        else:
            l_comp.append(l[i])
    return l_comp

def solve(acc):
    with open("input.in", "r") as f:
        lines = f.read().split("\n")
        
    solutions = [[acc, acc]]
    for line in lines[::-1]:
        instruction = line.split()
        aux = []                                           
        if "if" in line:
            Y = int(instruction[-1])
            if instruction[-2] == ">":
                for ini, fin in solutions:
                
                    if fin <= Y:
                        aux.append([ini, fin])
                    elif ini <= Y:
                         aux.append([ini, Y])
                    
                    a = apply_instruction(ini, instruction[2:5])
                    b = apply_instruction(fin, instruction[2:5])
                    a, b = min(a, b), max(a, b)
                    
                    if a > Y:
                        aux.append([a, b])
                    elif b > Y:
                         aux.append([Y+1, b])
                    
            elif instruction[-2] == "<":
                for ini, fin in solutions:
                 
                    if ini >= Y:
                        aux.append([ini, fin])
                    elif fin >= Y:
                         aux.append([Y, fin])
                        
                    a = apply_instruction(ini, instruction[2:5])
                    b = apply_instruction(fin, instruction[2:5])
                    a, b = min(a, b), max(a, b)
                    
                    if b < Y:
                        aux.append([a, b])
                    elif a < Y:
                        aux.append([a, Y-1])
        else:
            for ini, fin in solutions:
                a = apply_instruction(ini, instruction[2:5])
                b = apply_instruction(fin, instruction[2:5])
                a, b = min(a, b), max(a, b)
                aux.append([a, b])
                
        solutions = compact(aux)
    
    sol = 0
    for ini, fin in solutions:
        sol += fin-ini+1
    print(sol)
    
solve(2026)