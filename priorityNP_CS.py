n_processes = int(input("Enter the number of processes : "))

processes = {}

for i in range(n_processes):
    print(f"For process P{i + 1}")
    at = int(input("Enter the arrival time : "))
    bt = int(input("Enter the CPU burst time : "))
    priority = int(input("Enter the priority : "))
    processes["P" + str(i + 1)] = (at, bt, priority)

sorted_processes = dict(sorted(processes.items(), key=lambda x: x[1][0]))

# start time at the arrival time of the first process
time = list(sorted_processes.values())[0][0]

completion_time = {}
turnaround_time = {}
waiting_time = {}

while len(completion_time.keys()) < n_processes:
    # processes that have arrived and are not yet completed
    readyQ = {p: val for p, val in sorted_processes.items()
              if val[0] <= time and p not in completion_time}

    if not readyQ:
        time += 1
        continue

    # choose process with smallest priority value (assuming smaller => higher priority)
    current_p = min(readyQ, key=lambda x: readyQ[x][2])

    at_curr, bt_curr, pr_curr = sorted_processes[current_p]

    completion_time[current_p] = time + bt_curr
    time += bt_curr
    turnaround_time[current_p] = completion_time[current_p] - at_curr
    waiting_time[current_p] = turnaround_time[current_p] - bt_curr

print("Pid\tAT\tBT\tPR\tCT\tTAT\tWT")
for p, val in sorted_processes.items():
    at, bt, priority = val
    ct = completion_time[p]
    tat = turnaround_time[p]
    wt = waiting_time[p]
    print(f"{p}\t{at}\t{bt}\t{priority}\t{ct}\t{tat}\t{wt}")
