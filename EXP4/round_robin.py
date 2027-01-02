# Round Robin Scheduling

processes = [
    ["P1", 0, 5],
    ["P2", 1, 3],
    ["P3", 2, 8],
    ["P4", 3, 6]
]

quantum = 2

time = 0
queue = []
pending = sorted(processes, key=lambda p: p[1])

remaining = {p[0]: p[2] for p in processes}
completion = {}

while pending or queue:

    while pending and pending[0][1] <= time:
        queue.append(pending.pop(0))

    if not queue:
        time += 1
        continue

    p = queue.pop(0)
    pid = p[0]

    duration = min(quantum, remaining[pid])

    time += duration
    remaining[pid] -= duration

    while pending and pending[0][1] <= time:
        queue.append(pending.pop(0))

    if remaining[pid] == 0:
        completion[pid] = time
    else:
        queue.append(p)

total_wt = 0
total_tat = 0

print("Round Robin Scheduling")
print("PID\tAT\tBT\tCT\tWT\tTAT")

for p in processes:

    pid, at, bt = p

    ct = completion[pid]
    tat = ct - at
    wt = tat - bt

    print(pid, at, bt, ct, wt, tat, sep="\t")

    total_wt += wt
    total_tat += tat

n = len(processes)

print("Average Waiting Time:", total_wt / n)
print("Average Turnaround Time:", total_tat / n)