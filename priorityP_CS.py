n_processes = int(input("Enter the number of processes : "))

processes = {}

for i in range(n_processes):
    print(f"For process P{i + 1}")
    at = int(input("Enter the arrival time : "))
    bt = int(input("Enter the CPU burst time : "))
    priority = int(input("Enter the priority : "))
    # store as [arrival, burst, priority, remaining]
    processes["P" + str(i + 1)] = [at, bt, priority, 0]

sorted_processes = dict(sorted(processes.items(), key=lambda x: x[1][0]))

# start time at arrival time of the first process
time = list(sorted_processes.values())[0][0]

completed = {}
ready_queue = []
ct = {}
tat = {}
wt = {}

# initialize remaining times
for p in sorted_processes:
    sorted_processes[p][3] = sorted_processes[p][1]

while len(completed) < n_processes:

    # add arrived processes to ready queue
    for p, vals in sorted_processes.items():
        at, bt, pr, rem = vals
        if at <= time and p not in completed and p not in ready_queue:
            ready_queue.append(p)

    if ready_queue:
        # sort by priority then by arrival time (smaller priority value => higher priority)
        ready_queue.sort(key=lambda x: (sorted_processes[x][2], sorted_processes[x][0]))
        current = ready_queue[0]

        # execute for 1 time unit
        sorted_processes[current][3] -= 1
        time += 1

        # if finished, record completion and remove from ready queue
        if sorted_processes[current][3] == 0:
            ct[current] = time
            completed[current] = True
            ready_queue.remove(current)
    else:
        # no process ready: advance time
        time += 1

# compute turnaround and waiting times
for p in sorted_processes:
    at, bt, pr, _ = sorted_processes[p]
    tat[p] = ct[p] - at
    wt[p] = tat[p] - bt

avg_tat = sum(tat.values()) / n_processes
avg_wt = sum(wt.values()) / n_processes

print("\nProcess \tAT\tBT\tPrio\tCT\tTAT\tWT")
for p in sorted_processes:
    print(f"{p}\t{sorted_processes[p][0]}\t{sorted_processes[p][1]}\t"
          f"{sorted_processes[p][2]}\t{ct[p]}\t{tat[p]}\t{wt[p]}")

print("\nAverage Turnaround Time:", round(avg_tat, 2))
print("Average Waiting Time:", round(avg_wt, 2))
