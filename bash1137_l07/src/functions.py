"""
------------------------------------------------------------------------
Functions
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-15"
------------------------------------------------------------------------
"""
import random

def hi_lo_game(high):
    """
    -------------------------------------------------------
    Plays a random higher-lower guessing game.
    Use: count = hi_lo_game(high)
    -------------------------------------------------------
    Parameters:
        high - maximum random value (int > 1)
    Returns:
        count - the number of guesses the user made (int)
    -------------------------------------------------------
    """
    target_number = random.randint(1, high)
    count = 0
    while True:
        guess = int(input(f"Guess the number between 1 and {high}: "))
        count += 1
        if guess == target_number:
            print(f"Congratulations! You guessed the number {target_number} correctly.")
            break
        elif guess < target_number:
            print("Too low. Try again.")
        else:
            print("Too high. Try again.")
    return count

def power_of_two(target):
    """
    -------------------------------------------------------
    Determines the nearest power of 2 greater than or equal to
    a given target.
    Use: power = power_of_two(target)
    -------------------------------------------------------
    Parameters:
        target - value to find nearest power of 2 (int >= 0)
    Returns:
        power - first power of 2 >= target (int)
    -------------------------------------------------------
    """
    power = 1
    while power < target:
        power *= 2
    return power

def sum_squares(target):
    """
    -------------------------------------------------------
    Determines the sum of squares closest to, and greater than or
    equal to, a target value.
    Use: final = sum_squares(target)
    -------------------------------------------------------
    Parameters:
        target - target value (int >= 0)
    Returns:
        final - the final sum of squares >= target (int)
    -------------------------------------------------------
    """
    final = 0
    n = 1
    while True:
        current_sum = sum(i**2 for i in range(1, n+1))
        
        if current_sum >= target:
            final = current_sum
            break
        
        n += 1
    
    return final

def meal_costs():
    """
    -------------------------------------------------------
    Asks a user the costs of breakfast, lunch, and supper for each
    day the user was away. Assumes there is at least one day, and
    after entering data for each day asks the user whether they want
    to enter data for another day. Calculates total costs for meals.
    Use: b_total, l_total, s_total, a_total = meal_costs()
    -------------------------------------------------------
    Returns:
        b_total - total breakfasts cost (float)
        l_total - total lunches cost (float)
        s_total - total suppers cost (float)
        a_total - all meals cost (float)
    ------------------------------------------------------
    """
    b_total = 0
    l_total = 0
    s_total = 0
    a_total = 0
    
    another_day = True
    
    while another_day:
        breakfast_cost = float(input("Enter the cost of breakfast for the day: "))
        lunch_cost = float(input("Enter the cost of lunch for the day: "))
        supper_cost = float(input("Enter the cost of supper for the day: "))
        
        b_total += breakfast_cost
        l_total += lunch_cost
        s_total += supper_cost
        
        day_total = breakfast_cost + lunch_cost + supper_cost
        
        a_total += day_total
        
        response = input("Do you want to enter data for another day? (yes/no): ")
        
        another_day = response.lower() == 'yes'
    
    return b_total, l_total, s_total, a_total

def employee_payroll():
    """
    -------------------------------------------------------
    Calculates and returns the weekly employee payroll for all employees
    in an organization. For each employee, ask the user for the employee ID
    number, the hourly wage rate, and the number of hours worked during a week.
    An employee number of zero indicates the end of user input.
    Each employee is paid 1.5 times their regular hourly rate for all hours
    over 40. A tax amount of 3.625 percent of gross salary is deducted.
    Use: total, average = employee_payroll()
    -------------------------------------------------------
    Returns:
        total - total net employee wages (i.e. after taxes) (float)
        average - average employee net wages (float)
    ------------------------------------------------------
    """
    total_wages = 0
    employee_count = 0
    
    while True:
        employee_id = int(input("Enter employee ID (0 to end): "))
        if employee_id == 0:
            break
        
        hourly_rate = float(input("Enter hourly wage rate: "))
        hours_worked = float(input("Enter hours worked during the week: "))
        
        if hours_worked <= 40:
            gross_wages = hours_worked * hourly_rate
        else:
            gross_wages = 40 * hourly_rate + (hours_worked - 40) * 1.5 * hourly_rate
        
        net_wages = gross_wages * (1 - 0.03625)
        
        total_wages += net_wages
        employee_count += 1
    
    if employee_count == 0:
        return 0, 0
    
    average_wages = total_wages / employee_count
    return total_wages, average_wages
