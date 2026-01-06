"""
------------------------------------------------------------------------
Functions
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-09"
------------------------------------------------------------------------
"""
def factorial_calculator(number):
    """
    -------------------------------------------------------
    Calculates and returns the factorial of number.
    Use: product = factorial_calculator(number)
    -------------------------------------------------------
    Parameters:
        number - number to factorial (int > 0)
    Returns:
        product - number! (int)
    ------------------------------------------------------
    """
    product = 1
    
    for i in range(2, number + 1):
        product *= i
    
    return product if number > 1 else 1

def calories_burned(per_min, minutes):
    """
    ------------------------------------------------------
    Prints a table of the number of calories burned 
    every five minutes.
    Given the number of calories burned per minute (per_min)
    and the total number of minutes run (minutes).
    The function uses a for loop.
    Aligns the results and prints with 1 decimal accuracy 
    for the calories burned.
    Use: calories_burned(per_min, minutes)
    ------------------------------------------------------
    Parameters:
        per_min (float): Number of calories 
        burned per minute.
        minutes (int): Total number of minutes run.

    Returns:
        None
    ------------------------------------------------------
    """
    print("Minutes  Calories Burned")
    print("------------------------")
    for min_run in range(5, minutes + 1, 5):
        calories = per_min * min_run
        print(f"{min_run:<8d} {calories:>14.1f}")
    
    return None

def arrow_down(rows):
    """
    ------------------------------------------------------
    Prints an arrow of # characters pointing down.
    Use: arrow_down(rows)
    ------------------------------------------------------
    Parameters:
        rows (int): The number of rows in the arrow.

    Returns:
        None
    ------------------------------------------------------
    """
    for i in range(rows):
        arrow_row = " " * i + "#" + " " * (2 * (rows - i - 1) - 1) + "#" * (i != rows - 1)
        print(arrow_row)
        
    return None

def multiplication_table(start_num, stop_num):
    """
    -------------------------------------------------------
    Prints a multiplication table for values from start_num to stop_num.
    Use: multiplication_table(start_num, stop_num)
    -------------------------------------------------------
    Parameters:
        start_num - the range start value (int)
        stop_num - the range stop value (int)
    Returns:
        None
    ------------------------------------------------------
    """
    print(" " * 7, end="")  
    for i in range(start_num, stop_num + 1):
        print(f"{i:4d}", end="")
    print("\n    " + "-" * (5 * (stop_num - start_num + 1)))

    for i in range(start_num, stop_num + 1):
        print(f"{i:2d} |", end="")  
        for j in range(start_num, stop_num + 1):
            print(f"{i * j:4d}", end="")
        print()

    return None

def range_total(start, increment, count):
    """
    -------------------------------------------------------
    Uses a for loop to sum values from start by increment.
    Use: total = range_total(start, increment, count)
    -------------------------------------------------------
    Parameters:
        start - the range start value (int)
        increment - the range increment (int)
        count - the number of values in the range (int)
    Returns:
        total - the sum of the range (int)
    ------------------------------------------------------
    """
    total = 0
    for i in range(count):
        total += start
        start += increment
    return total


  
