def count_paths(filename):
    adj_dict = {}
    with open(filename) as file:
        for line in file:
            line = line.split(':')
            line[1] = line[1].strip().split(' ')
            adj_dict[line[0]] = line[1]
    
    paths = path_counter(adj_dict)
    print(paths)

def path_counter(adj_list):
    def dfs(node):
        # complete path found
        if node == 'out':
            return 1
        count = 0
        # explore every neighbour
        for neighbour in adj_list[node]:
            count += dfs(neighbour)
        # return total paths from this node 
        return count
    # start from 'you'
    return dfs('you')

import functools

def count_paths_pt_2(filename):
    adj_dict = {}   
    with open(filename) as file:
        for line in file:
            parts = line.split(':')
            adj_dict[parts[0]] = parts[1].strip().split()
    
    @functools.cache
    def dfs(node, fft, dac):
        new_fft = fft or (node == 'fft')
        new_dac = dac or (node == 'dac')
        
        if node == 'out':
            return 1 if new_fft and new_dac else 0
        
        count = 0
        for neighbour in adj_dict.get(node, []):
            count += dfs(neighbour, new_fft, new_dac)
        return count
    
    result = dfs('svr', False, False)
    print(result)
    return result

count_paths_pt_2('day_11/input.txt')