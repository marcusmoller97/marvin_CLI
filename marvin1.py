#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""functions from marvin1 to main"""

import marvin2


def greet():
    """
    present yourself to marvin
    """
    name = input("What is your name? ")
    print("\nMarvin says:\n")
    print(f"Hello {name} - I'm the all knowing Marvin!")
    print("What can I do for you?!")


def celcius_to_fahrenheit():
    """
    Converts temperatures
    """
    print("Hi and welcome to the temperature converter.")
    temperature = input("What is the temperature in celsius? ")
    temperature = round((float(temperature) * (9 / 5) + 32), 2)

    print("The temperature is: " + str(temperature) + " Fahrenheit.")

def points_to_grade():
    """
    Grades a score
    """
    max_score = float(input("What is the maximum score? "))
    score = float(input("What is your score? "))

    if score >= max_score * 0.90:
        print("score: A")
    elif score >= 0.80 * max_score:
        print("score B")
    elif score >= max_score * 0.70:
        print("score: C")
    elif score >= max_score * 0.60:
        print("score: D")
    elif score < max_score * 60:
        print("score: F")


def sum_and_average():
    """
    Counts the sum and mean value.
    """
    print("Welcome to the sum and mean value program.")
    print("Enter a number or write 'done' to exit program: ")

    statement = True
    counter = 0
    numbers = 0
    mean_value = 0

    while statement is True:
        user_input = input("Enter a number: ")
        if user_input == "done":
            mean_value = round(numbers / counter, 2)
            statement = False
        else:
            numbers += float(user_input)
            counter += 1
    numbers = round(numbers, 2)
    print(
        "The sum of all numbers are "
        + str(numbers)
        + " and the average is "
        + str(mean_value)
    )


def hyphen_string():
    """
    Concatenates a string with hyphens
    """
    counter = 0
    concatenated_word = ""

    input_word = input("Choice a word: ")
    for char in input_word:
        counter += 1
        if counter == len(input_word):
            concatenated_word += char * counter
        else:
            concatenated_word += (char * counter) + "-"
        print(concatenated_word)


def compare_numbers():
    """
    Funciton that compares numbers
    """
    user_input = ""

    condition = 0
    statement = True

    comparing_result = ""
    starting_value = 0
    comparing_value = 0
    while True:
        try:
            starting_input = input("Enter a input: ")
            starting_value = int(starting_input)
            break
        except ValueError:
            if starting_input == "done":
                statement = False
                break
            else:
                print("not a number")
    while statement is True:
        try:
            if user_input == "" and condition == 0:
                comparing_value = starting_value
                condition += 1
            else:
                user_input = input("Enter a input: ")
                starting_value = int(user_input)
                if comparing_value < starting_value:
                    print("larger!")
                    comparing_value = starting_value
                elif comparing_value > starting_value:
                    print("smaller!")
                    comparing_value = starting_value
                elif comparing_value == starting_value:
                    print("same!")
                    comparing_value = starting_value
        except ValueError:
            if user_input == "done":
                statement = False
            else:
                print("not a number!")

        print(comparing_result)


def validate_ssn():
    """
    Validates if social security number is valid or not
    """
    print("Compare values")

    social_security_number = ""

    social_security_number = input("Enter social security number: ")
    if "-" in social_security_number:
        social_security_number = social_security_number.replace("-", "")

    total_amount = marvin2.calculate_luhna_sum(ssn_digits=social_security_number)

    if total_amount % 10 == 0:
        print("Valid")
    else:
        print("Not valid")


def robber_language():
    """
    Function that makes a word into robber language
    """
    user_word = input("Ange ett ord: ")
    consonants = "bcdfghjklmnpqrstvwxz"

    new_word = ""

    for letter in user_word:
        if letter in consonants:
            new_word += letter + "o" + letter
        else:
            new_word += letter
    print(new_word)


def match_letters():
    """
    Searches for letters in a word.
    """
    user_input = input("Write a word: ")
    user_input_2 = input("Write some letters: ")

    first_word = user_input.lower()
    compared_chars = user_input_2.lower()
    counter = 0
    matched_word = ""
    for letter in compared_chars:
        if letter in first_word and letter not in matched_word:
            matched_word += letter
            counter += 1

    print(len(compared_chars))
    if counter == len(compared_chars):
        print("Match!")
    else:
        print("No match!")


def slang_names():
    """
    Gives a concatenated sland name for two people
    """
    vocals = "a e i o u y"
    first_name = ""
    second_name = ""

    first_name_input = input("Enter a name: ")
    second_name_input = input("Enter another name: ")
    for letter in first_name_input:
        if letter in vocals:
            break
        else:
            first_name += letter

    for letter in second_name_input:
        if letter in vocals:
            second_name += letter
        elif second_name != "":
            second_name += letter

    print(first_name + second_name)
