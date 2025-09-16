#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
    Functions for marvin3.
"""

def pick(backpack, item, index=None):
    """ 
        function that takes a list and inserts a element
    """
    try:
        if index is not None:
            index = int(index)
        if index is None:
            backpack.append(item)
            print(f"The element {item} has been added succesful.")
        elif index < len(backpack):
            backpack.insert(index, item)
            print(f"The element {item} has been added on the index {index}")
        else:
            print(f"Error {index} is out of range.")
    except TypeError:
        print(f"Error! The index {index} is out of range")
    return backpack

def inventory(backpack):
    """ Prints the list and how many elements there are in the list."""
    print(f" This is the list: {backpack} and there is {len(backpack)} elements in the list.")

def drop(backpack, item):
    """
        To delete items in the backpack
    """
    try:
        backpack.remove(item)
        print(f"The element {item} has succesfully been removed.")
    except ValueError:
        print(f"Error. The element {item} is not in list.")
    return backpack

def swap(backpack, item1, item2):
    """
        Changes the place of the elemts in a list
    """
    try:
        index1 = backpack.index(item1)
        index2 = backpack.index(item2)

        backpack[index2] = item1
        backpack[index1] = item2
        
        print(f"The element {item1} has succesfully changed place with {item2}.")
    except ValueError:
        print(f"Error the element of {item1} or {item2} are not in the list.")
    return backpack
