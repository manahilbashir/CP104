"""
------------------------------------------------------------------------
Functions
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2023-03-16"
------------------------------------------------------------------------
"""
def winner():
    """
    -------------------------------------------------------
    Asks the user to enter a series of strings representing the
    output of a game. Counts how many times the strings "blue" and "grey"
    appear in the input. Returns the counts for each string.
    Use: blue_count, grey_count = winner()
    -------------------------------------------------------
    Returns:
        blue_count - the number of times "blue" appeared (int)
        grey_count - the number of times "grey" appeared (int)
    ------------------------------------------------------
    """
    blue_count = 0
    grey_count = 0
    
    while True:
        user_input = input("Enter a string (empty string to end): ")
        
        if user_input == "":
            break
        
        blue_count += user_input.count("blue")
        grey_count += user_input.count("grey")
    
    return blue_count, grey_count

def is_prime_number(number):
    """
    -------------------------------------------------------
    Determines if number is a prime number.
    Use: is_prime = is_prime_number(number)
    -------------------------------------------------------
    Parameters:
        number - an integer (int > 1)
    Returns:
        is_prime - True if number is prime, False otherwise (bool)
    ------------------------------------------------------
    """
    is_prime = False
    
    if number == 2:
        is_prime = True
    elif number < 2 or number % 2 == 0:
        is_prime = False
    else:
        divisor = 3
        while divisor * divisor <= number:
            if number % divisor == 0:
                is_prime = False
                break
            divisor += 2
        else:
            is_prime = True
    
    return is_prime

def interest_data(principal_amount, interest_rate, payment):
    """
    -------------------------------------------------------
    Prints a table of monthly interest and payments on a loan.
    Use: interest_data(principal_amount, interest_rate, payment)
    -------------------------------------------------------
    Parameters:
        principal_amount - original value of a loan (float > 0)
        interest_rate - yearly interest interest_rate as a % (float >= 0)
        payment - the monthly payment (float > 0)
    Returns:
        None
    ------------------------------------------------------
    """
    remaining_amount = principal_amount
    month = 1
    
    print(f"Principal:   ${principal_amount:.2f}")
    print(f"Interest rate: {interest_rate:.2f}%")
    print(f"Monthly payment: ${payment:.2f}")
    print("----------------------------------")
    print("Month   Interest   Payment   Balance")
    print("----------------------------------")
    
    while remaining_amount > 0:
        interest = remaining_amount * (interest_rate / 100 / 12)
        if remaining_amount < payment:
            payment = remaining_amount + interest
        remaining_amount -= payment - interest
        
        print(f"   {month}\t{interest:.2f}\t   {payment:.2f}\t   {remaining_amount:.2f}")
        
        month += 1
    
    return None

def count_digits(number):
    """
    -------------------------------------------------------
    Counts the number of digits in an integer.
    Use: digits = count_digits(number)
    -------------------------------------------------------
    Parameters:
        number - an integer (int)
    Returns:
        digits - the number of digits in number (int)
    ------------------------------------------------------
    """
    digits = 0
    num = abs(number)
    
    if num == 0:
        digits = 1
    else:
        while num > 0:
            digits += 1
            num //= 10
    
    return digits

def sum_of_factors(number):
    """
    -------------------------------------------------------
    Determines the sum of factors of an integer not including
    the integer itself. An integer's factors are the whole numbers
    that the integer can be evenly divided by.
    Use: total = sum_of_factors(number)
    -------------------------------------------------------
    Parameters:
        number - a positive integer (int >= 1)
    Returns:
        total - the total of number's factors (int)
    ------------------------------------------------------
    """
    total = 0
    divisor = 1
    
    while divisor < number:
        if number % divisor == 0:
            total += divisor
        divisor += 1
    
    return total
