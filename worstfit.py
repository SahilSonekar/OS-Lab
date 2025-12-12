blocks = list(map(int, input("Enter block sizes (space separated):- ").split()))
processes = list(map(int, input("Enter process sizes (space separated):- ").split()))

allocation = [-1] * len(processes)
used = [False] * len(blocks)

print("Process\tBlock Allocated")
for i, p in enumerate(processes):
    worst_idx = -1
    worst_diff = None
    for j, b in enumerate(blocks):
        if (not used[j]) and b >= p:
            diff = b - p
            if worst_idx == -1 or diff > worst_diff:
                worst_idx = j
                worst_diff = diff
    if worst_idx != -1:
        allocation[i] = worst_idx
        used[worst_idx] = True
        print(f"{p}\tBlock {allocation[i] + 1}")
    else:
        print(f"{p}\tNot Allocated")
