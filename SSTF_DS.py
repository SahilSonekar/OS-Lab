requests = list(map(int, input("Enter disk requests separated by space: ").split()))
head = int(input("Enter initial head position: "))

visited = [False] * len(requests)
seek_count = 0

for i in range(len(requests)):
    min_distance = float('inf')
    index = -1

    for j in range(len(requests)):
        if not visited[j]:
            distance = abs(head - requests[j])
            if distance < min_distance:
                min_distance = distance
                index = j

    visited[index] = True
    seek_count += min_distance
    head = requests[index]

print("\nTotal Seek Time:", seek_count)
