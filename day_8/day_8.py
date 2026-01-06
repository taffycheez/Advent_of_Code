import math

def junction_circuits(filename):
    coordinates = []
    # extracting coordinates as tuples
    with open(filename) as file:
        for line in file:
            line = line.strip().split(',')
            coordinates.append((int(line[0]), int(line[1]), int(line[2])))
    # creating 2d list of size n^2 which stores distances between each set of coordinates
    # it is half empty
    distances = [[None] * len(coordinates) for _ in range(len(coordinates))]
    for i, (x, y, z) in enumerate(coordinates):
        for j, (x_1, y_1, z_1) in enumerate(coordinates[i+1:], start=i+1):
            distance = (x - x_1) ** 2 + (y - y_1) ** 2 + (z - z_1)**2
            distances[i][j] = distance
    # creating an adjacency list representing the 10 shortest connections
    connections = {}
    for _ in range(1000):
        min_distance = min(distance for row in distances for distance in row if distance)
        for i, row in enumerate(distances):
            if min_distance in row:
                j = row.index(min_distance)
                coord = coordinates[i]
                coord_1 = coordinates[j]
                connections.setdefault(coord, []).append(coord_1)
                connections.setdefault(coord_1, []).append(coord)
                distances[i][j] = None
    # using depth-first search on the adjacency list to determine the length of each circuit
    # circuits of one junction box are not counted
    circuit_lengths = []
    while connections:
        length, visited = find_length_using_dfs(next(iter(connections.keys())), connections)
        for node in visited:
            del connections[node]
        circuit_lengths.append(length)
    # deleting minimum element until only 3 remain
    while len(circuit_lengths) > 3:
        circuit_lengths.remove(min(circuit_lengths))
    # finding product of lengths
    print(math.prod(circuit_lengths)) 

def find_length_using_dfs(node, adj_list):
    stack = [node]
    length = 0
    visited = []
    while stack:
        node = stack.pop()
        if node not in visited:
            length += 1
            visited.append(node)
            for neighbour in adj_list[node]:
                if neighbour not in visited:
                    stack.append(neighbour)
    return length, visited

def one_circuit(filename):
    coordinates = []
    # extracting coordinates as tuples
    with open(filename) as file:
        for line in file:
            line = line.strip().split(',')
            coordinates.append((int(line[0]), int(line[1]), int(line[2])))
    # creating 2d list of size n^2 which stores distances between each set of coordinates
    # it is half empty
    distances = [[None] * len(coordinates) for _ in range(len(coordinates))]
    for i, (x, y, z) in enumerate(coordinates):
        for j, (x_1, y_1, z_1) in enumerate(coordinates[i+1:], start=i+1):
            distance = ((x - x_1) ** 2 + (y - y_1) ** 2 + (z - z_1)**2) ** 0.5
            distances[i][j] = distance
    # creating an adjacency list until each coordinate is in the graph
    connections = {}
    counter = 0
    while len(connections) < len(coordinates):
        if counter % 50 == 0:
            print(counter)
        min_distance = min(distance for row in distances for distance in row if distance)
        for i, row in enumerate(distances):
            if min_distance in row:
                j = row.index(min_distance)
                coord = coordinates[i]
                coord_1 = coordinates[j]    
                connections.setdefault(coord, []).append(coord_1)
                connections.setdefault(coord_1, []).append(coord)
                distances[i][j] = None
        counter += 1
    # extracting the 'end' x-coordinates
    print(coord, coord_1)

one_circuit('day_8/input.txt')

# ran but it took very long. fixes after advice from ai:
# - using squared euclidian distance (integer operations faster than floating point)