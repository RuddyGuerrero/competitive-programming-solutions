with open("everybody_codes_e2026_q01_p3.txt", "r") as ftx:
    li = [int(x) for x in ftx.read().split(",")]
sol = 0
for x in li:
    p = 3
    while p*p-1 < x:
        p += 2
    sol += p*p-1 - x
print(sol)

