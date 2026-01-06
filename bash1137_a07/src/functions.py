"""
------------------------------------------------------------------------
Functions
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-23"
------------------------------------------------------------------------
"""
def list_of_factors(number):
    """
    -------------------------------------------------------
    Determines the factors of a given integer.
    Use: factors = list_of_factors(number)
    -------------------------------------------------------
    Parameters:
        number (int): An integer greater than 0.
    Returns:
        list: A list of factors that make up the input
         number (excluding the number itself).
    -------------------------------------------------------
    """
    factors = []
    for i in range(1, number):
        if number % i == 0:
            factors.append(i)
    return factors

def list_of_positives():
    """
    -------------------------------------------------------
    Gets a list of positive numbers from a user.
    Negative numbers are ignored. Enter 0 to stop entries.
    Use: number_list = list_of_positives()
    -------------------------------------------------------
    Returns:
        number_list - A list of positive integers (list of int)
    ------------------------------------------------------
    """
    number_list = []
    while True:
        user_input = input("Enter a positive number (enter 0 to stop): ")
        if user_input == '0':
            break
        try:
            number = int(user_input)
            if number > 0:
                number_list.append(number)
        except ValueError:
            print("Invalid input! Please enter a valid integer.")
    return number_list

def find_indexes(numbers, target_number):
    """
    -------------------------------------------------------
    Finds the indexes of target_number in numbers.
    Use: index_list = find_indexes(numbers, target_number)
    -------------------------------------------------------
    Parameters:
        numbers - list of values (list)
        target_number - value to look for in num_list (*)
    Returns:
        index_list - list of indexes of target_number (list of int)
    -------------------------------------------------------
    """
    index_list = []
    for index, number in enumerate(numbers):
        if number == target_number:
            index_list.append(index)
    return index_list

def list_subtraction(minuend, subtrahend):
    """
    -------------------------------------------------------
    Alters the contents of minuend so that it does not contain
    any values in subtrahend.
    i.e. the values in the first list that appear in the second list
    are removed from the first list.
    Use: list_subtraction(minuend, subtrahend)
    -------------------------------------------------------
    Parameters:
        minuend - a list of values (list)
        subtrahend - a list of values to not include in difference (list)
    Returns:
        None
    ------------------------------------------------------
    """
    minuend[:] = [num for num in minuend if num not in subtrahend]
    
    return None

def check_sorted(numbers):
    """
    -------------------------------------------------------
    Determines whether a list is sorted.
    Use: in_order, index = check_sorted(numbers)
    -------------------------------------------------------
    Parameters:
        numbers - a list of numbers (list)
    Returns:
        in_order - True if numbers is sorted, False otherwise (bool)
        index - index of first value not in order,
            -1 if in_order is True (int)
    ------------------------------------------------------
    """
    in_order = True
    index = -1
    
    for i in range(1, len(numbers)):
        if numbers[i] < numbers[i - 1]:
            in_order = False
            index = i
            break
    
    return in_order, index






