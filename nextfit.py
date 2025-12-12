blocks = list(map(int, input("Enter block sizes (space separated):- ").split()))
processes = list(map(int, input("Enter process sizes (space separated):- ").split()))

allocation = [-1] * len(processes)
used = [False] * len(blocks)
last_alloc = 0  # index where we will start searching next time

print("Process\tBlock Allocated")
for i, p in enumerate(processes):
    n = len(blocks)
    allocated = False
    # search n blocks starting from last_alloc (wrap-around)
    for k in range(n):
        j = (last_alloc + k) % n
        if (not used[j]) and blocks[j] >= p:
            allocation[i] = j
            used[j] = True
            last_alloc = j  # next search will start from here
            allocated = True
            break
    if allocated:
        print(f"{p}\tBlock {allocation[i] + 1}")
    else:
        print(f"{p}\tNot Allocated")
