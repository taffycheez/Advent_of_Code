# joltages = []

# with open("day_3/input.txt") as file:
#     for bank in file:
#         joltage = 0
#         bank = bank.rstrip()
#         max = 0
#         # first digit
#         for battery in bank[:-1]:
#             if int(battery) > max:
#                 max = int(battery)
#         joltage += max * 10
#         # second digit
#         loc = bank.index(str(max))
#         max = 0
#         for battery in bank[loc + 1:]:
#             if int(battery) > max:
#                 max = int(battery)
#         joltage += max
#         joltages.append(joltage)
        
# print(sum(joltages))

joltages = []

with open("day_3/input.txt") as file:
    for bank in file:
        joltage = 0
        bank = bank.rstrip()
        print(bank)
        for i in range(12):
            max = 0
            for battery in bank[:len(bank)-11+i]:
                if int(battery) > max:
                    max = int(battery)
            joltage += max * (10 ** (11-i))
            loc = bank.index(str(max))
            bank = bank[loc + 1:]
            print(joltage)
            print(bank)
        
        joltages.append(joltage)
        
print(sum(joltages))