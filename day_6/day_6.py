def cephalopod_math(filename):
    result = 0
    worksheet = {}
    with open(filename) as file:
        for line in file:
            for index, char in enumerate(line.strip().split()):
                worksheet.setdefault(index, []).append(char)
    for equation in worksheet.values():
        if equation[-1] == '+':
            answer = 0
            for number in equation[:-1]:
                answer += int(number)
        else:
            answer = 1
            for number in equation[:-1]:
                answer *= int(number)
        result += answer
    return result

def real_cephalopod_math(filename):
    result = 0
    key = []
    with open(filename) as file:
        lines = file.readlines()
    numbers = [None] * len(lines[0])
    operators = lines[-1]
    prev = operators[0]
    len_count = 0
    # creating a list of lists containing an operator and the length of the largest corresponding number
    for char in operators[1:]:
        if char == '+' or char == '*':
            key.append((prev, len_count))
            len_count = 0
            prev = char
        else:
            len_count += 1
    key.append((prev, len_count + 1))
    print(key)
    # for each of these tuples we need to find the correct numbers
    for i, line in enumerate(lines[:-1]):
        index = 0
        for _, len_count in key:
            for j in range(len_count + 1):
                if line[index].isdigit():
                    try:
                        numbers[index] += line[index]
                    except:
                        numbers[index] = line[index]
                index += 1
    print(numbers)
    # now we apply the operation to the numbers
    index = 0
    for operator, len_count in key:
        if operator == '+':
            answer = 0
        else:
            answer = 1
        for j in range(len_count + 1):
            num = numbers[index]
            if num:
                num = int(num)
                if operator == '+':
                    answer += num
                else:
                    answer *= num
            index += 1
            print(answer)
        result += answer
    print(result)
            

real_cephalopod_math('day_6/input.txt')