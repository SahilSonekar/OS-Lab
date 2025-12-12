# Optimal Page Replacement

frames = int(input("Enter number of frames: "))
refs = list(map(int, input("Enter pages separated by space: ").split()))

opt = []
faults = 0

print("\nStep\tRef\tFrames\tHit/Miss")
for i, page in enumerate(refs, start=1):

    if page in opt:
        status = "Hit"
    else:
        status = "Miss"
        faults += 1

        if len(opt) < frames:
            opt.append(page)
        else:
            future = refs[i:]
            next_use = {}

            for f in opt:
                try:
                    next_use[f] = future.index(f)
                except ValueError:
                    next_use[f] = float('inf')

            victim = max(next_use, key=next_use.get)
            idx = opt.index(victim)
            opt[idx] = page

    disp = opt.copy()
    while len(disp) < frames:
        disp.append('-')

    print(f"{i}\t{page}\t{disp}\t{status}")

print("\nTotal Optimal Page Faults:", faults)
