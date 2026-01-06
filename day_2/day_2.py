invalids = []

with open("day_2/input.txt", 'r') as file:
    content = file.read()
    id_list = content.split(',')
    for id_range in id_list:
        ids = id_range.split('-')
        for id in range(int(ids[0]), int(ids[1]) + 1):
            invalid = False
            id = list(str(id))
            lenid = len(id)
            for n in range(1, lenid // 2 + 1): # checking all possible pattern lengths
                if lenid % n == 0: # pattern length fits in id
                    for i in range(lenid-n):
                        if id[i] != id[i+n]:
                            invalid = False
                            break
                        invalid = True
                    if invalid:
                        invalids.append(int(''.join(id)))
                        break
                


print(sum([invalid for invalid in invalids]))
