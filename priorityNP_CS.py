# Priority Scheduling (Non-Preemptive)

n = int(input("Enter number of processes: "))

at = [0] * n   # Arrival Time
bt = [0] * n   # Burst Time
pr = [0] * n   # Priority (lower value = higher priority)

for i in range(n):
    at[i] = int(input(f"Arrival Time of P{i}: "))
    bt[i] = int(input(f"Burst Time of P{i}: "))
    pr[i] = int(input(f"Priority of P{i}: "))

wt = [0] * n    # Waiting Time
tat = [0] * n   # Turnaround Time
rt = [0] * n    # Response Time

completed = [False] * n
done = 0
time = 0

while done < n:
    idx = -1
    min_pr = float('inf')

    # Select highest priority among arrived processes
    for i in range(n):
        if at[i] <= time and not completed[i] and pr[i] < min_pr:
                min_pr = pr[i]
                idx = i

    # If no process has arrived yet, advance time
    if idx == -1:
        time += 1
        continue

    # Execute selected process (non-preemptive)
    wt[idx] = time - at[idx]
    rt[idx] = wt[idx]           # RT = WT (non-preemptive)
    time += bt[idx]
    tat[idx] = wt[idx] + bt[idx]

    completed[idx] = True
    done += 1

# Output
print("\nP\tAT\tBT\tPR\tWT\tTAT\tRT")
for i in range(n):
    print(f"P{i}\t{at[i]}\t{bt[i]}\t{pr[i]}\t{wt[i]}\t{tat[i]}\t{rt[i]}")

print(f"\nAverage Waiting Time     = {sum(wt)/n:.2f}")
print(f"Average Turnaround Time  = {sum(tat)/n:.2f}")
print(f"Average Response Time    = {sum(rt)/n:.2f}")
