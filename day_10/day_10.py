import re
import itertools

def fewest_button_presses(filename):
    # extracting a dictionary of binary numbers
    # keys are 'goals' (diagrams)
    # values are lists of buttons as binary numbers
    lights = []
    with open(filename) as file:
        for line in file:
            s_diagram = re.findall(r"\[(.*?)\]", line)[0]
            diagram = 0b0
            for index, char in enumerate(s_diagram):
                if char == '#':
                    diagram += 1 << index
            num_lights = len(s_diagram)
            button_str = re.findall(r"\((.*?)\)", line)
            buttons = []
            for button in button_str:
                binary_button = 0b0
                for num in button.split(','):
                    if num.strip():
                        binary_button |= (1 << int(num))
                buttons.append(binary_button)
            lights.append((diagram, buttons))
    
    presses = []
    for goal, button_list in lights:
        presses.append(whatever(goal, button_list))
    print(sum(presses))

def whatever(goal, button_list):
    """given a goal number and a list of binary 'buttons' that can be pressed this function returns the least
       number of buttons that must be pressed to attain the goal"""
    length = len(button_list)   
    min_presses = float('inf')
    for mask in range(1 << length):
        test = 0
        presses = 0
        for i in range(length):
            if mask & (1 << i):
                test ^= button_list[i]
                presses += 1
        if test == goal:
            min_presses = min(min_presses, presses)
            if min_presses == 0:
                return min_presses
        
    return min_presses

    # # iterating through amount of buttons chosen
    # # starting at 1, ending at length of button list
    # for i in range(length + 1):
    #     # generate a list of all possible combinations of indexes of that amount
    #     combos = itertools.combinations(list(range(length)), i)
    #     # iterate through each combination of indexes
    #     for indexes in combos:
    #         # apply the combination
    #         test = 0
    #         for index in indexes:
    #             test ^= button_list[index]
    #         # does the combination result in the goal number? if so, return the number of buttons pressed
    #         if test == goal:
    #             return i

import numpy as np

def button_presses_joltage(filename):
    with open(filename) as file:
        voltages = []
        buttons = []
        for line in file:
            # extracting voltages
            voltages_list = re.findall(r"\{(.*?)\}", line)[0]
            voltages_line = []
            for voltage in voltages_list.split(','):
                voltages_line.append(int(voltage))
            voltages.append(voltages_line)
            # extracting buttons
            button_str = re.findall(r"\((.*?)\)", line)
            button_line = []   
            for button in button_str:
                button_nums = []
                for num in button.split(','):
                    button_nums.append(int(num))
                button_line.append(button_nums)
            buttons.append(button_line)
    # creating dict matching voltage to its binary form (even and odd = 0 and 1)
    parity_dict = {}
    for voltage_list in voltages:
        binary_voltage = 0
        voltage_key = ''
        for i, voltage in enumerate(voltage_list):
            if voltage % 2 == 1:
                binary_voltage |= (1 << i)
            voltage_key += str(voltage)
            voltage_key += ','
        parity_dict[voltage_key] = binary_voltage

    presses = []
    for i in range(len(voltages)):
        voltage = voltages[i]
        voltage_key = ''
        for v in voltage:
            voltage_key += str(v) + ','
        buttons_list = buttons[i]
        min_presses, result = whatever_2(parity_dict[voltage_key], buttons_list)
        print(min_presses, result)
    
    print(presses)
        
    
def whatever_2(goal, button_list):
    """given a goal binary number and a list of position 'buttons' that can be pressed this function returns the least
       number of buttons that must be pressed to attain the goal, as well as the result goal list"""
    length = len(button_list)   
    min_presses = float('inf')
    # for number in the range 1 to 2^n
    for mask in range(1 << length):
        # create test array
        test = 0
        result = [0] * len(bin(goal)[:2])
        # initialise press counter
        presses = 0
        # starting at one button pressed and ending with all buttons pressed
        for i in range(length):
            if mask & (1 << i):
                to_add = 0
                for b in button_list[i]:
                    to_add |= (1 << b)
                test ^= to_add
                for index in bin(to_add)[2:]:
                    result[int(index)] += 1
                presses += 1
        if test == goal:
            min_presses = min(min_presses, presses)
        
    return min_presses, result

button_presses_joltage('day_10/test.txt')