n_processes = int(input("Enter the number of processes : "))

processes = {}

for i in range(n_processes):
    print(f"For process P{i + 1}")
    at = int(input("Enter the arrival time : "))
    bt = int(input("Enter the CPU burst time : "))
    processes["P" + str(i + 1)] = (at, bt)

sorted_processes = dict(sorted(processes.items(), key=lambda x: x[1][0]))

tq = int(input("Enter the time quantum : "))

time = 0
remaining_bt = {p: bt for p, (at, bt) in sorted_processes.items()}
completion_time = {}
turnaround_time = {}
waiting_time = {}
response_time = {}
penalty_ratio = {}

ready_queue = []

while True:

    # Add processes that arrived by current time
    for p, (at, bt) in sorted_processes.items():
        if at <= time and p not in ready_queue and p not in completion_time:
            ready_queue.append(p)

    # If queue empty, jump to next arrival
    if not ready_queue:
        next_at = min([at for p, (at, bt) in sorted_processes.items()
                       if p not in ready_queue and p not in completion_time],
                      default=None)
        if next_at is None:
            break
        time = next_at
        continue

    current_p = ready_queue.pop(0)

    if current_p not in response_time:
        response_time[current_p] = time

    execution_time = min(tq, remaining_bt[current_p])
    time += execution_time
    remaining_bt[current_p] -= execution_time

    for p, (at, bt) in sorted_processes.items():
        if at <= time and p not in ready_queue and p not in completion_time and p != current_p:
            ready_queue.append(p)

    if remaining_bt[current_p] == 0:
        completion_time[current_p] = time
        turnaround_time[current_p] = completion_time[current_p] - sorted_processes[current_p][0]
        waiting_time[current_p] = turnaround_time[current_p] - sorted_processes[current_p][1]
        penalty_ratio[current_p] = turnaround_time[current_p] / sorted_processes[current_p][1]
    else:
        ready_queue.append(current_p)

print("Process\tAT\tBT\tCT\tTAT\tWT\tRT\tPR")
for p, (at, bt) in sorted_processes.items():
    ct = completion_time[p]
    tat = turnaround_time[p]
    wt = waiting_time[p]
    rt = response_time[p]
    pr = penalty_ratio[p]
    print(f"{p}\t{at}\t{bt}\t{ct}\t{tat}\t{wt}\t{rt}\t{pr:.2f}")

print(f"Average Completion Time : {(sum(completion_time.values()) / n_processes):.2f}")
print(f"Average Turnaround Time : {(sum(turnaround_time.values()) / n_processes):.2f}")
print(f"Average Waiting Time : {(sum(waiting_time.values()) / n_processes):.2f}")
print(f"Average Response Time : {(sum(response_time.values()) / n_processes):.2f}")
print(f"Average Penalty Ratio : {(sum(penalty_ratio.values()) / n_processes):.2f}")
