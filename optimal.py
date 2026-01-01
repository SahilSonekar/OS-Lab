frames = int(input("Enter number of frames: "))
pages = list(map(int, input("Enter pages separated by space: ").split()))

opt = []
faults = 0

print("\nPages\tFrames\t\tHit/Miss")
for i, page in enumerate(pages, start=1):

    if page in opt:
        status = "Hit"
    else:
        status = "Miss"
        faults += 1

        if len(opt) < frames:
            opt.append(page)
        else:
            future = pages[i:]
            next_use = {}

            for f in opt:
                if f in future:
                    next_use[f] = future.index(f)
                else:
                    next_use[f] = float('inf')

            victim = max(next_use, key=next_use.get)
            opt[opt.index(victim)] = page


    disp = opt + ['-'] * (frames - len(opt))
    print(f"{page}\t{disp}\t{status}")

print("\nTotal Optimal Page Faults:", faults)
