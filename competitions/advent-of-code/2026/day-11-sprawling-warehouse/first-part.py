def apply_instruction(acc, instruction):
    if instruction[0] == "acc":
        acc += int(instruction[2])
    else:
        acc = int(instruction[0]) - acc
    return acc

def solve(acc):
    with open("input.in", "r") as f:
        lines = f.read().split("\n")
    for line in lines:
        instruction = line.split()
        if "if" in line:
            if instruction[-2] == "<" and acc < int(instruction[-1]):
                acc = apply_instruction(acc, instruction[2:5])
            elif instruction[-2] == ">" and acc > int(instruction[-1]):
                acc = apply_instruction(acc, instruction[2:5])
        else:
            acc = apply_instruction(acc, instruction[2:5])
    print(acc)
    
solve(2026)