#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""main document for marvin"""
import marvin1
import marvin2
import inventory
import emission_functions

def main():
    """
    Marvin with a simple menu to start up with.
    Marvin doesnt do anything, just presents a menu with some choices.
    You should add functinoality to Marvin.
    """
    marvin_image = r"""
            __
    _(\    |@@|
    (__/\__ \--/ __
    \___|----|  |   __
        \ }{ /\ )_ / _\
        /\__/\ \__O (__
        (--/\--)    \__/
        _)(  )(_
        `---''---`
    """

    """
    Its an eternal loop, until q is pressed.
    It should check the choice done by the user and call a appropriate
    function.
    """
    backpack =[]
    stop = False
    while not stop:
        print(chr(27) + "[2J" + chr(27) + "[;H")
        print(marvin_image)
        print("Hi, I'm Marvin. I know it all. What can I do for you?")
        print("1) Present yourself to Marvin.")
        print("2) Celsius to Fahrenheit.")
        print("3) Grade you're score.")
        print("4) Sum and mean value.")
        print("5) Fun with string.")
        print("6) Bigger, larger amd same.")
        print("7) Validate social security number.")
        print("8) Print a word with 'Rövarspråket'.")
        print("9) Create ssn.")
        print("10) Create acronym.")
        print("11) Randomize a string.") 
        print("12) Search for a country.")
        print("13) Show emission change.")
        print("14) Show the emission change.")
        print("15) Get full information about a country.")
        print("a1) Letters in string.")
        print("a3) Concatenate names.") 
        print("q) Quit.")
        print("\nTry out my 'inv' commands!")

        choice = input("--> ")

        if choice == "q":
            print("Bye, bye - and welcome back anytime!")
            stop = True
        elif choice == "1":
            marvin1.greet()
        elif choice == "2":
            marvin1.celsius_to_farenheit()
        elif choice == "3":
            marvin1.sum_and_average()
        elif choice == "4":
            marvin1.mean_value()
        elif choice == "5":
            marvin1.hyphen_string()
        elif choice == "6":
            marvin1.compare_numbers()
        elif choice == "7":
            marvin1.validate_ssn()
        elif choice == "8":
            marvin1.robber_language()
        elif choice == "9":
            print(marvin2.create_ssn(user_input=input("Enter you're bithdate: ")))
        elif choice == "10":
            print(marvin2.get_acronym(arg = input("Enter something: ")))
        elif choice == "11":
            random_string = input("Enter something: ")
            print(f"{random_string} --> {marvin2.randomize_string(random_string)}")
        elif choice == "12":
            input_1 = input("Enter a string: ")
            input_2 = input("Enter a second string: ")
            print(marvin2.find_all_indexes(input_1, input_2))
        elif choice == "13":
            search_word = input("Enter a country: ")
            try:
                a_list = emission_functions.search_country(search_word)
                print("Following countries were found: ", a_list)
            except ValueError:
                print("Country does not exist!")
        elif choice == "14":
            input_string = input("Enter a country, a year, another year: ")
            try:
                input_string = input_string.split(",")
                input_string[1] = int(input_string[1])
                input_string[2] = int(input_string[2])
                first = input_string[0]
                second = input_string[1]
                third = input_string[2]
                result = emission_functions.get_country_change_for_years(first, second, third)
                print_string = (
                                input_string[0] +  ":" 
                                + str(result)
                                + "%"
                            )
                print(print_string)
            except ValueError:
                print("Wrong year!")
        elif choice == "15":
            country_name = input("Enter a country: ")
            try:
                country_data = emission_functions.get_country_data(country_name)
                emission_functions.print_country_data(country_data)
            except ValueError:
                print("You did not enter a valid country!")
        elif choice == "a1":
            marvin1.match_letters()
        elif choice == "a3":
            marvin1.slang_names()
        elif "inv" in choice:
            input_list = choice.split()
            if len(input_list) == 1:
                inventory.inventory(backpack)
            elif len(input_list) == 3:
                item = input_list[2]
                if input_list[1] == "pick":
                    inventory.pick(backpack, item, index=None)
                elif input_list[1] == "drop":
                    inventory.drop(backpack, item)
            elif len(input_list) == 4:
                if input_list[1] == "pick":
                    item = input_list[2]
                    index = int(input_list[3])
                    inventory.pick(backpack, item, index)
                elif input_list[1] == "swap":
                    item1 = input_list[2]
                    item2 = input_list[3] 
                    inventory.swap(backpack, item1, item2)
        else:
            print("That is not a valid choice. You can only choose from the menu.")
        if not stop:
            input("\nPress enter to continue...")

if __name__ == "__main__":
    main()
