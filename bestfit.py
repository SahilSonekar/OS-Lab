blocks = list(map(int, input("Enter block sizes (space separated):- ").split()))
processes = list(map(int, input("Enter process sizes (space separated):- ").split()))

allocation = [-1] * len(processes)
used = [False] * len(blocks)

print("Process\tBlock Allocated")
for i, p in enumerate(processes):
    best_idx = -1
    best_diff = None
    for j, b in enumerate(blocks):
        if (not used[j]) and b >= p:
            diff = b - p
            if best_idx == -1 or diff < best_diff:
                best_idx = j
                best_diff = diff
    if best_idx != -1:
        allocation[i] = best_idx
        used[best_idx] = True
        print(f"{p}\tBlock {allocation[i] + 1}")
    else:
        print(f"{p}\tNot Allocated")
