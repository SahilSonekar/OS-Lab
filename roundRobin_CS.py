# Round Robin Scheduling

n = int(input("Enter number of processes: "))
tq = int(input("Enter Time Quantum: "))

at = [0] * n
bt = [0] * n
rt = [0] * n    # Remaining Time

for i in range(n):
    at[i] = int(input(f"Arrival Time of P{i}: "))
    bt[i] = int(input(f"Burst Time of P{i}: "))
    rt[i] = bt[i]

wt = [0] * n
tat = [0] * n
ct = [0] * n

time = 0
done = 0
completed = [False] * n
queue = []

# Initially add processes that arrive at time 0
for i in range(n):
    if at[i] == 0:
        queue.append(i)

while done < n:
    if not queue:
        time += 1
        for i in range(n):
            if at[i] <= time and not completed[i] and i not in queue:
                queue.append(i)
        continue

    idx = queue.pop(0)

    # execute for time quantum or remaining time
    exec_time = min(tq, rt[idx])
    rt[idx] -= exec_time
    time += exec_time

    # check newly arrived processes
    for i in range(n):
        if at[i] <= time and not completed[i] and i not in queue and rt[i] > 0:
            queue.append(i)

    # if process completes
    if rt[idx] == 0:
        completed[idx] = True
        done += 1
        ct[idx] = time
        tat[idx] = ct[idx] - at[idx]
        wt[idx] = tat[idx] - bt[idx]
    else:
        queue.append(idx)

# Output
print("\nP\tAT\tBT\tCT\tTAT\tWT")
for i in range(n):
    print(f"P{i}\t{at[i]}\t{bt[i]}\t{ct[i]}\t{tat[i]}\t{wt[i]}")

print(f"\nAvg WT  = {sum(wt)/n:.2f}")
print(f"Avg TAT = {sum(tat)/n:.2f}")
