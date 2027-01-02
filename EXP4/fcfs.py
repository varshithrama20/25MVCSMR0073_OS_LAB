# First Come First Served Scheduling

processes = [
    ["P1", 0, 5],
    ["P2", 1, 3],
    ["P3", 2, 8],
    ["P4", 3, 6]
]

time = 0
total_wt = 0
total_tat = 0

print("FCFS Scheduling")
print("PID\tAT\tBT\tCT\tWT\tTAT")

for p in processes:
    pid, at, bt = p

    time = max(time, at)
    ct = time + bt

    tat = ct - at
    wt = tat - bt

    print(pid, at, bt, ct, wt, tat, sep="\t")

    total_wt += wt
    total_tat += tat

    time = ct

n = len(processes)

print("Average Waiting Time:", total_wt / n)
print("Average Turnaround Time:", total_tat / n)