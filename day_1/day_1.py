counter = 50
password = 0

with open("day_1/input.txt") as file:
    for line in file:
        x = int(line[1:])
        if line[0] == 'L': # rotate left
            counter -= x
            if counter < 0: # more than one full rotation
                if counter != -x: # did not start at 0
                    password -= counter // 100 # number of rotations
                else: # started at 0
                    password -= (counter // 100 + 1)
        else:
            counter += x # rotate right
            if counter > 99:
                if counter % 100 == 0: # don't count 0 twice
                    password += (counter // 100 - 1)
                else:
                    password += counter // 100
        counter = counter % 100 
        if counter == 0:
            password += 1

print(password)

# elegant solution

