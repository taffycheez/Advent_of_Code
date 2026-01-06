diagram = []
with open("day_4/input.txt") as file:
    for line in file:
        diagram.append(list(line.rstrip()))

# forklift_rolls = 0
# for x in range(len(diagram)):
#     line = diagram[x]
#     length = len(line)
#     for y in range(length):
#         roll = line[y]
#         if roll == '.':
#             continue
#         adj_count = 0
#         # rolls above
#         if x-1 >= 0:
#             if y-1 >= 0:
#                 if diagram[x-1][y-1] == '@':
#                     adj_count += 1
#             if diagram[x-1][y] == '@':
#                 adj_count += 1
#             if y+1 < length:
#                 if diagram[x-1][y+1] == '@':
#                     adj_count += 1
#         # rolls adjacent
#         if y-1 >= 0:
#             if line[y-1] == '@':
#                 adj_count += 1
#         if y+1 < length:
#             if line[y+1] == '@':
#                 adj_count += 1
#         # rolls below
#         if x+1 < len(diagram):
#             if y-1 >= 0:
#                 if diagram[x+1][y-1] == '@':
#                     adj_count += 1
#             if diagram[x+1][y] == '@':
#                 adj_count += 1
#             if y+1 < length:
#                 if diagram[x+1][y+1] == '@':
#                     adj_count += 1
#         if adj_count < 4:
#             forklift_rolls += 1
# print(forklift_rolls)

# ROWS = len(diagram)
# COLS = len(diagram[0])
# NEIGHBOURS = [(-1, -1),(-1, 0),(-1, 1),(0, 1),(1, 1),(1, 0),(1, -1),(0, -1)]

# forklift_rolls = 0

# for x, line in enumerate(diagram):
#     for y, roll in enumerate(line):
#         if roll != '@':
#             continue
#         adj_count = 0
#         for x_shift, y_shift in NEIGHBOURS:
#             x_shifted, y_shifted = x + x_shift, y + y_shift
#             if 0 <= x_shifted < ROWS and 0 <= y_shifted < COLS and diagram[x_shifted][y_shifted] == '@':
#                 adj_count += 1
#         if adj_count < 4:
#             forklift_rolls += 1

# print(forklift_rolls)

ROWS = len(diagram)
COLS = len(diagram[0])
NEIGHBOURS = [(-1, -1),(-1, 0),(-1, 1),(0, 1),(1, 1),(1, 0),(1, -1),(0, -1)]

forklift_rolls = 0

while True:
    to_remove = []
    for x, line in enumerate(diagram):
        for y, roll in enumerate(line):
            if roll != '@':
                continue
            adj_count = 0
            for x_shift, y_shift in NEIGHBOURS:
                x_shifted, y_shifted = x + x_shift, y + y_shift
                if 0 <= x_shifted < ROWS and 0 <= y_shifted < COLS and diagram[x_shifted][y_shifted] == '@':
                    adj_count += 1
            if adj_count < 4:
                forklift_rolls += 1
                to_remove.append((x,y))
    if not to_remove:
        break
    for x, y in to_remove:
        print(diagram[x][y])
        diagram[x][y] = '.'
    print(diagram)

print(forklift_rolls)
