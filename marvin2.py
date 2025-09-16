#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
    functions for marvin2 to main
"""
import random
from random import randrange



def calculate_luhna_sum(ssn_digits):
    """
    Implementation of luhna sum
    """
    converted_number = 0
    number = 0
    counter = 1
    total_amount = 0

    for char in ssn_digits:
        converted_number = int(char)
        if counter % 2 != 0:
            number = converted_number * 2
            if number > 10:
                first_digit = number // 10
                second_digit = number % 10
                number = first_digit + second_digit
                total_amount += number
            else:
                total_amount += number
        elif counter % 2 == 0:
            number = converted_number * 1
            total_amount += number
        counter += 1

    return total_amount


def create_ssn(user_input):
    """
    Creates a valid personal number
    """
    ssn_digits = user_input
    random_number = 0
    count = 0
    counter = 1
    while counter <= 3:
        random_number = randrange(10)
        ssn_digits += str(random_number)
        counter += 1
    total_amount = calculate_luhna_sum(ssn_digits)

    # convert total_amount to the nearest oneties
    rounded_up = round(int(total_amount), -1)
    if rounded_up > int(total_amount):
        pass
    else:
        rounded_up += 10
    last_digit = rounded_up - total_amount

    ssn_digits += str(last_digit)

    final_ssn_digits = ""
    for letter in ssn_digits:
        if count == 5:
            final_ssn_digits += letter + "-"
            count += 1
        else:
            final_ssn_digits += letter
            count += 1
    return final_ssn_digits

def get_acronym(arg):
    """
        Creates a acronym
    """
    acronym = ""

    for letter in arg:
        if letter.isupper():
            acronym += letter
    
    return acronym

def randomize_string(random_string):
    """
        Ranodmize a string using the random shuffle import
    """
    randomize_list = list(random_string)
    new_string = ""

    random.shuffle(randomize_list)

    for word in randomize_list:
        new_string += word

    return new_string

def find_all_indexes(input_1, input_2):
    """
        Function that finds the indexplaces for a specific letter 
    """
    input_list = list(input_1)
    
    index_list = []
    index_string = ""

    counter = 0
    while counter < len(input_list):
        try:
            index = input_1.index(input_2, counter)
            index_list.append(index)
            counter = index + len(input_2)
        except ValueError:
            break
    
    for count, ele in enumerate(index_list):
        if count == len(index_list) - 1:
            index_string += str(ele)
        else:
            index_string += str(ele) + ","
    
    return index_string
