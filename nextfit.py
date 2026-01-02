blocks = list(map(int, input("Enter block sizes (space separated):- ").split()))
processes = list(map(int, input("Enter process sizes (space separated):- ").split()))

allocation = [-1] * len(processes)
used = [False] * len(blocks)

last_allocated = 0   # Next Fit pointer

print("Process\tBlock Allocated")
for i, p in enumerate(processes):
    allocated = False
    count = 0
    j = last_allocated

    while count < len(blocks):
        if (not used[j]) and blocks[j] >= p:
            allocation[i] = j
            used[j] = True
            last_allocated = (j + 1) % len(blocks)
            allocated = True
            break
        j = (j + 1) % len(blocks)
        count += 1

    if allocated:
        print(f"{p}\tBlock {allocation[i] + 1}")
    else:
        print(f"{p}\tNot Allocated")
