#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
    Functions for information about emission
"""

import emission_data

def search_country(search_word):
    """
        Function that searches for countries
    """
    country_list = []
    some_test = search_word.lower()
    for keys in emission_data.country_data:
        if some_test in keys.lower(): 
            country_list.append(keys)
    if not country_list:
        raise ValueError()
    return country_list

def get_country_year_data_megaton(country, year):
    """
        Returns information about the pollution in a country
        for a year.
    """
    country_id = emission_data.country_data[country]["id"]
    if str(year) in "emission_1990":
        pollution = emission_data.emission_1990[country_id]
    elif str(year) in "emission_2005":
        pollution = emission_data.emission_2005[country_id]
    elif str(year) in "emission_2017":
        pollution = emission_data.emission_2017[country_id]
    else:
        raise ValueError()
    pollution *= 1000000
    return pollution

def get_country_change_for_years(country, year1, year2):
    """
        Compares the pollution between two years
    """
    first_year = get_country_year_data_megaton(country, year1)
    second_year = get_country_year_data_megaton(country, year2)

    change = (second_year/first_year - 1) * 100
    change = round(change, 2)
    return change

def get_country_data(country_name):
    """
        Creates a dictionary that stores information about 
        a country.
    """
    a_dictionary = {}
    a_dictionary["name"] = country_name
    if a_dictionary["name"] in emission_data.country_data:
        a_dictionary[1990] = {"emission": get_country_year_data_megaton(country_name, 1990)}
        a_dictionary[2005] = {"emission": get_country_year_data_megaton(country_name, 2005)}
        a_dictionary[2017] = {"emission": get_country_year_data_megaton(country_name, 2017)}
        a_dictionary["emission_change"] = (
                                            get_country_change_for_years(country_name, 1990, 2005),
                                            get_country_change_for_years(country_name, 2005, 2017)
                                        )

        for count, keys in enumerate(a_dictionary):
            if str(keys).isnumeric():
                if emission_data.country_data[country_name]["population"] == []:
                    for _ in range(3):
                        a_dictionary[1990]["population"] = None
                        a_dictionary[2005]["population"] = None
                        a_dictionary[2017]["population"] = None
                    break
                else:
                    a_dictionary[keys]["population"] = emission_data.country_data[country_name]["population"][count - 1]
            else: 
                continue
    else:
        raise ValueError
    
    return a_dictionary

def print_country_data(data):
    """
        Prints out the dictionary
    """
    print(data["name"])
    print(
        "1990:", data[1990]["emission"], 
        "\t2005:", data[2005]["emission"],
        "\t2017:", data[2017]["emission"]
    )

    print(
        "1990-2005: " + str(data["emission_change"][0]) + "%"
        + "\t2005-2017: " + str(data["emission_change"][1]) + "%"
    )
    if data[1990]["population"] is None:
        print(
        "1990: Missing population data!\t", 
        "2005: Missing population data!",
        "\t2017: Missing population data!"
    )
    else:
        print(
            "1990:", data[1990]["population"],
            "\t", "2005:", data[2005]["population"],
            "\t2017:", data[2017]["population"]
        )
        