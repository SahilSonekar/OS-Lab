requests = list(map(int, input("Enter disk requests separated by space: ").split()))
head = int(input("Enter initial head position: "))
seek_count = 0

for req in requests:
    distance = abs(head - req)
    seek_count += distance
    head = req

print("\nTotal Seek Time:", seek_count)
