frames = int(input("Enter the number of frames:- "))
pages = list(map(int, input("Enter pages separated with spaces:- ").split()))

lru = []
faults = 0

print("Pages\tFrames\t\t\tStatus")
for i in pages:
    if i in lru:
        status = "Hit"
        lru.remove(i)
        lru.append(i)
    else:
        status = "Miss"
        faults += 1
        if len(lru) < frames:
            lru.append(i)
        else:
            lru.pop(0)
            lru.append(i)

    disp = lru + (['-'] * max(0, frames - len(lru)))
    print(f"{i}\t{disp}\t\t{status}")

print("Total page fault:-", faults)
