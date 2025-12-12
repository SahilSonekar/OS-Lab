requests = list(map(int, input("Enter disk requests separated by space: ").split()))
disk_size = int(input("Enter disk size (maximum cylinder number): "))
head = int(input("Enter initial head position: "))
direction = input("Enter initial direction ('left' or 'right'): ").strip().lower()

reqs = sorted(requests)
left = [r for r in reqs if r < head]
right = [r for r in reqs if r >= head]

if direction == "left":
    order = left[::-1] + [0] + [disk_size] + right[::-1]
else:
    order = right + [disk_size] + [0] + left

print("Order    : ", end="")
for i in order:
    print(f"{i}\t", end="")
print()

distances = 0
seek_count = 0

for r in order:
    distances = abs(head - r)
    seek_count += distances
    head = r

print(f"Total head movement : {seek_count}")
print(f"Average head movement : {seek_count / len(reqs)}")


# 55 58 39 18 90 160 150 38 184