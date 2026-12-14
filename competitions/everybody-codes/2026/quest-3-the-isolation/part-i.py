with open("everybody_codes_e2026_q03_p1.txt", "r") as ftx:
    lines = ftx.read().split("\n")

tot = 0
for line in lines:
    line = line.replace('-', ' ').split()
    x = line[1][::-1]
    y = line[2][::-1]
    sol = 0
    for i in range(len(x)):
        sol += int(y[i]) * (int(x[i])**i)
    tot += sol
print(tot)