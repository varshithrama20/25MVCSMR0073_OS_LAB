# Priority Scheduling

processes = [
    ["P1", 0, 5, 2],
    ["P2", 1, 3, 3],
    ["P3", 2, 8, 1],
    ["P4", 3, 6, 4]
]

time = 0
completion = {}
pending = processes.copy()

while pending:

    ready = [p for p in pending if p[1] <= time]

    if not ready:
        time += 1
        continue

    p = min(ready, key=lambda x: x[3])

    pid, at, bt, priority = p

    time += bt
    completion[pid] = time

    pending.remove(p)

total_wt = 0
total_tat = 0

print("Priority Scheduling")
print("PID\tAT\tBT\tPR\tCT\tWT\tTAT")

for p in processes:

    pid, at, bt, priority = p

    ct = completion[pid]
    tat = ct - at
    wt = tat - bt

    print(pid, at, bt, priority, ct, wt, tat, sep="\t")

    total_wt += wt
    total_tat += tat

n = len(processes)

print("Average Waiting Time:", total_wt / n)
print("Average Turnaround Time:", total_tat / n)