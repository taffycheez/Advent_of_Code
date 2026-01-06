def largest_rectangle(filename):
    # extracting list of tuple tile coordinates
    coordinates = []
    with open(filename) as file:
        for line in file:
            x, y = line.split(',')
            coordinates.append((int(x), int(y)))
    coordinates.sort()
    # creating list of possible rectangle sizes
    rectangle_sizes = []
    for index, (x, y) in enumerate(coordinates):
        for x_1, y_1 in coordinates[index+1:]:
            if x_1 > x and y_1 > y:
                rectangle_size = (x_1 - x + 1) * (y_1 - y + 1)
                rectangle_sizes.append(rectangle_size)
    # printing the maximum
    print(max(rectangle_sizes))

def largest_rectangle_red_green(filename):
    # extracting list of tuple tile coordinates
    coordinates = []
    with open(filename) as file:
        for line in file:
            x, y = line.split(',')
            coordinates.append((int(x), int(y)))
    coordinates.sort()
    # creating dict of x-intervals for each y-coordinate
    rows = {}
    n = len(coordinates)
    for i in range(n):
        x1,y1 = coordinates[i]
        x2,y2 = coordinates[(i+1) % n]
        if x1 == x2: # vertical edge
            y_min, y_max = sorted([y1, y2])
            for y in range(y_min, y_max + 1):
                rows.setdefault(y, []).append(x1)
    for y, x_list in rows.items():
        if len(x_list) > 2:
            rows[y] = [min(x_list), max(x_list)]
    rectangle_sizes = []
    # now iterate through all possible pairs of red points which can form rectangle diagonals
    for x1, y1 in coordinates:
        for x2, y2 in coordinates:
            if x1 != x2 and y1 != y2:
                xL = min(x1, x2)
                xR = max(x1, x2)
                yB = min(y1, y2)
                yT = max(y1, y2)
                if check_row_inside_rectangle(rows, xL, xR, yT, yB):
                    rectangle_sizes.append((xR - xL + 1) * (yT - yB + 1))
    print(max(rectangle_sizes))

                

def check_row_inside_rectangle(rows, xL, xR, yT, yB):
    valid = True
    for y in range(yB, yT+1):
        xmin, xmax = rows[y]
        if xL < xmin or xR > xmax:
            valid = False
            return valid
    return valid
    # create_diagram(coordinates)
    # creating list of possible rectangle sizes
    # try have coordinates of red tiles separate?

    
def create_diagram(coordinates):
    min_x, max_x = min(coordinates)[0], max(coordinates)[0]
    min_y, max_y = min(x[1] for x in coordinates), max(x[1] for x in coordinates)
    diagram = [(max_x - min_x + 1) * ['.'] for _ in range(max_y - min_y + 1)]
    for x, y in coordinates:
        diagram[y-min_y][x-min_x] = '#'
    # filling up across between tiles
    for i, line in enumerate(diagram):
        xs = []
        for j, char in enumerate(line):
            if char == '#':
                xs.append(j)
        if len(xs) > 1:
            start = min(xs)
            end = max(xs)
            for j in range(start+1, end):
                diagram[i][j] = 'X'
    # filling up down between tiles
    ys = {}
    for i, line in enumerate(diagram):
        for j, char in enumerate(line):
            if char == '#' or char == 'X':
                ys.setdefault(j, []).append(i)
        for j, i in ys.items():
            if len(i) > 1:
                start = min(i)
                end = max(i)
                for k in range(start+1, end):
                    diagram[k][j] = 'X'
    with open('day_9/output.txt', 'w') as file:
        for line in diagram:
            file.write(''.join(line))

largest_rectangle_red_green('day_9/input.txt')