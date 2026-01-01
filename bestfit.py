blocks = list(map(int, input("Enter block sizes (space separated):- ").split()))
processes = list(map(int, input("Enter process sizes (space separated):- ").split()))

allocation = [-1] * len(processes)
used = [False] * len(blocks)

print("Process\tBlock Allocated")
for i, p in enumerate(processes):
    best_idx = -1
    min_diff = float('inf')

    for j, b in enumerate(blocks):
        diff = b - p
        if (not used[j]) and b >= p and diff < min_diff:
                min_diff = diff
                best_idx = j

    if best_idx != -1:
        allocation[i] = best_idx
        used[best_idx] = True
        print(f"{p}\tBlock {best_idx + 1}")
    else:
        print(f"{p}\tNot Allocated")
