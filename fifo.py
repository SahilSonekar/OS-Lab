frames = int(input("Enter the number of frames:- "))
pages = list(map(int, input("Enter pages seprated with spaces:- ").split()))

fifo = []
faults = 0
pointer = 0

print("Pages\tFrames\t\t\tStatus")
for i in pages:
    if i in fifo:
        status = "Hit"
    else:
        status = "Miss"
        faults += 1

        if len(fifo) < frames:
            fifo.append(i)
        else:
            fifo[pointer] = i
            pointer = (pointer + 1) % frames

    disp = fifo + (['-'] * (frames - len(fifo)))

    print(f"{i}\t{disp}\t\t{status}")

print("Total page fault:- ", faults)