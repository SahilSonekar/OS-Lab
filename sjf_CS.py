# Shortest Job First (Non-Preemptive) 

n = int(input("Enter number of processes: "))

at = [0]*n
bt = [0]*n

for i in range(n):
    at[i] = int(input(f"Arrival Time of P{i}: "))
    bt[i] = int(input(f"Burst Time of P{i}: "))

wt = [0]*n
tat = [0]*n
rt = [0]*n

done = 0
time = 0
completed = [False]*n

while done < n:
    idx = -1
    min_bt = float('inf')
    for i in range(n):
        if at[i] <= time and not completed[i] and bt[i] < min_bt:
            min_bt = bt[i]
            idx = i

    if idx == -1:
        time += 1
        continue

    # start process idx at current time
    wt[idx] = time - at[idx]
    rt[idx] = wt[idx]               # For non-preemptive: RT == WT
    time += bt[idx]                 # run to completion
    tat[idx] = wt[idx] + bt[idx]
    # pr[idx] = (tat[idx] / bt[idx]) if bt[idx] != 0 else 0.0

    completed[idx] = True
    done += 1

# outputs
print("\nP\tAT\tBT\tWT\tTAT\tRT\tPR")
for i in range(n):
    print(f"P{i}\t{at[i]}\t{bt[i]}\t{wt[i]}\t{tat[i]}\t{rt[i]}")

print(f"\nAvg WT = {sum(wt)/n:.2f}")
print(f"Avg TAT = {sum(tat)/n:.2f}")
print(f"Avg RT = {sum(rt)/n:.2f}")
# print(f"Avg PR = {sum(pr)/n:.2f}")
