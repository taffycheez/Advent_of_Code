# fresh = []
# freshcount = 0

# with open('day_5/input.txt') as file:
#     for line in file:
#         if '-' in line:
#             line = line.split('-')
#             fresh.append((int(line[0]), int(line[1])))
#         elif line != '\n':
#             id = int(line.rstrip())
#             for low, high in fresh:
#                 if low <= id <= high:
#                     freshcount += 1
#                     print(id)
#                     break

# print(freshcount)

freshcount = 0
ranges = []

with open('day_5/input.txt') as file:
    for line in file:
        if '-' in line:
            line = line.split('-')
            start = int(line[0])
            end = int(line[1])
            ranges.append((start, end))

ranges.sort() # python automatically sorts a list of tuples based on the first element with 2nd element as secondary key
# this ensures that a range cannot start later than the following one, making iteration easier

old_ranges = []
iter = 0
while (old_ranges == []) or (old_ranges != ranges):
    old_ranges = ranges.copy()
    # looping through all ranges starting at the second
    for (start, end) in ranges[1:]:
        # initialising previous start and end to compare to
        i = ranges.index((start, end))
        other_start = ranges[i-1][0]
        other_end = ranges[i-1][1]
        # if start is within the other range
        if other_start <= start <= other_end:
            range = [(other_start, max(end, other_end))]
        # if end is within the other range
        elif other_start <= end <= other_end:
            range = [(min(start, other_start), other_end)]
        # if no overlap
        else:
            # leave as is
            continue
        ranges = ranges[:i-1] + range + ranges[i+1:]
    iter += 1
print(ranges)

for start, end in list(set(ranges)):
    freshcount += end - start + 1

print(freshcount)