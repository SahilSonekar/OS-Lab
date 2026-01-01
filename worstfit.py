blocks = list(map(int, input("Enter block sizes (space separated):- ").split()))
processes = list(map(int, input("Enter process sizes (space separated):- ").split()))

allocation = [-1] * len(processes)
used = [False] * len(blocks)

print("Process\tBlock Allocated")
for i, p in enumerate(processes):
    worst_idx = -1
    max_diff = -1

    for j, b in enumerate(blocks):
        diff = b - p
        if (not used[j]) and b >= p and diff > max_diff:
            worst_idx = j
            worst_diff = diff
            
    if worst_idx != -1:
        allocation[i] = worst_idx
        used[worst_idx] = True
        print(f"{p}\tBlock {allocation[i] + 1}")
    else:
        print(f"{p}\tNot Allocated")
