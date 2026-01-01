# Priority Scheduling (Preemptive)

n = int(input("Enter number of processes: "))

at = [0] * n
bt = [0] * n
pr = [0] * n
rt = [0] * n    # Remaining Time

for i in range(n):
    at[i] = int(input(f"Arrival Time of P{i}: "))
    bt[i] = int(input(f"Burst Time of P{i}: "))
    pr[i] = int(input(f"Priority of P{i}: "))
    rt[i] = bt[i]

wt = [0] * n
tat = [0] * n
ct = [0] * n

done = 0
time = 0
completed = [False] * n

while done < n:
    idx = -1
    min_pr = float('inf')

    # select process with highest priority (lower value)
    for i in range(n):
        if at[i] <= time and not completed[i] and rt[i] > 0 and pr[i] < min_pr:
            min_pr = pr[i]
            idx = i

    # CPU idle
    if idx == -1:
        time += 1
        continue

    # execute for 1 unit (preemptive)
    rt[idx] -= 1
    time += 1

    # if process completes
    if rt[idx] == 0:
        completed[idx] = True
        done += 1
        ct[idx] = time
        tat[idx] = ct[idx] - at[idx]
        wt[idx] = tat[idx] - bt[idx]

# Output
print("\nP\tAT\tBT\tPR\tCT\tTAT\tWT")
for i in range(n):
    print(f"P{i}\t{at[i]}\t{bt[i]}\t{pr[i]}\t{ct[i]}\t{tat[i]}\t{wt[i]}")

print(f"\nAvg WT  = {sum(wt)/n:.2f}")
print(f"Avg TAT = {sum(tat)/n:.2f}")
