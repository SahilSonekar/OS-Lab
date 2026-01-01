n = int(input("Enter the number of processes: "))

at = [0]*n  # arrival times
bt = [0]*n  # burst times

for i in range(n):
    at[i] = int(input(f"Enter Arrival Time for Process {i}: "))
    bt[i] = int(input(f"Enter Burst Time for Process {i}: "))

# Combine all process data and sort by arrival time
processes = list(zip(range(n), at, bt))
processes.sort(key=lambda x: x[1])  

wt = [0] * n
tat = [0] * n
rt = [0] * n
pr = [0.0] * n

time = 0  # current CPU time

# Scheduling calculations
for pid, arrival, burst in processes:

    # If CPU is idle
    if time < arrival:
        time = arrival

    wt[pid] = time - arrival
    rt[pid] = wt[pid]                     # FCFS → response time = waiting time
    time += burst
    tat[pid] = wt[pid] + bt[pid]
    pr[pid] = tat[pid] / burst if burst != 0 else 0.0

total_time = max(tat[i] + at[i] for i in range(n))
throughput = n / total_time if total_time > 0 else 0.0

# Output results
print("\nPROCESS\tAT\tBT\tWT\tTAT\tRT\tPENALTY RATIO")
for i in range(n):
    print(f"P{i}\t{at[i]}\t{bt[i]}\t{wt[i]}\t{tat[i]}\t{rt[i]}\t{pr[i]:.2f}")

print(f"\nAverage Waiting Time = {(sum(wt)/ n):.2f}")
print(f"Average Turnaround Time = {(sum(tat)/n):.2f}")
print(f"Average Response Time = {(sum(rt)/n):.2f}")
print(f"Average Penalty Ratio = {(sum(pr)/n):.2f}")
print(f"Throughput = {throughput:.3f}\n")
