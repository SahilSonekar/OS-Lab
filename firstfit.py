blocks = list(map(int, input("Enter block sizes (space separated):- ").split()))
processes = list(map(int, input("Enter process sizes (space separated):- ").split()))

allocation = [-1] * len(processes)  
used = [False] * len(blocks)        

print("Process\tBlock Allocated")
for i, p in enumerate(processes):
    allocated = False
    for j, b in enumerate(blocks):
        if (not used[j]) and b >= p:
            allocation[i] = j
            used[j] = True
            allocated = True
            break
    if allocated:
        print(f"{p}\tBlock {allocation[i] + 1}")
    else:
        print(f"{p}\tNot Allocated")


# 100 500 200 300 600
# 212 417 112 426