with open("everybody_codes_e2026_q01_p1.txt", "r") as ftx:
    li = [int(x) for x in ftx.read().split(",")]

sol = 0
for x in li:
    sol += (int((x-1)**(1/2)) + 1)**2 - x
print(sol)


    
