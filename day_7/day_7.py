def understand_beam(filename):
    split_count = 0
    with open(filename) as file:
        diagram = [list(line.rstrip()) for line in file]
    for i, line in enumerate(diagram[:-1]):
        # creating beam paths
        for j, char in enumerate(line):
            if char == '^' and diagram[i-1][j] == '|':
                # counting each successful split
                split_count += 1
                diagram[i][j-1] = '|'
                diagram[i][j+1] = '|'
                diagram[i+1][j-1] = '|'
                diagram[i+1][j+1] = '|'
            elif char == 'S':
                diagram[i+1][j] = '|'
            elif char == '|':
                if diagram[i+1][j] == '.':
                    diagram[i+1][j] = '|'
    for line in diagram:
        print(''.join(line))
    print(split_count)

def quantum_beam(filename):

    with open(filename) as file:
        diagram = [list(line.rstrip()) for line in file]
    # creating beam paths
    for i, line in enumerate(diagram[:-1]):
        for j, char in enumerate(line):
            if char == '^' and diagram[i-1][j] == '|':
                diagram[i][j-1] = '|'
                diagram[i][j+1] = '|'
                diagram[i+1][j-1] = '|'
                diagram[i+1][j+1] = '|'
            elif char == 'S':
                diagram[i+1][j] = '|'
            elif char == '|':
                if diagram[i+1][j] == '.':
                    diagram[i+1][j] = '|'
    # counting timelines
    timelines = [[0] * len(diagram[0]) for _ in range(len(diagram))]
    # for simplicity go through only every other line (the ones without splitters)
    for i in range(1, len(diagram), 2):
        line = diagram[i]
        for j, char in enumerate(line):
            if char == '|':
                if diagram[i-1][j] == 'S':
                    timelines[i][j] += 1
                    continue
                if j > 0 and diagram[i-2][j-1] == '|' and diagram[i-1][j-1] == '^':
                    timelines[i][j] += timelines[i-2][j-1]
                if (j < len(line) - 1) and diagram[i-2][j+1] == '|' and diagram[i-1][j+1] == '^':
                    timelines[i][j] += timelines[i-2][j+1]
                if diagram[i-2][j] == '|':
                    timelines[i][j] += timelines[i-2][j]
    # printing timelines counter
    for i in range(1, len(diagram), 2):
        print(timelines[i])
    # printing diagram 
    for line in diagram:
        print(''.join(line))
    timeline_count = sum(timelines[-1])
    print(timeline_count)

quantum_beam('day_7/input.txt')