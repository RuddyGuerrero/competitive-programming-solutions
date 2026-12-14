with open("everybody_codes_e2026_q01_p2.txt", "r") as ftx:
    li = [int(x) for x in ftx.read().split(",")]
sol = 0
for x in li:
    p = 3
    while 4 * (p-1) < x:
        p += 1
    sol += 4 * (p-1) - x
print(sol)

