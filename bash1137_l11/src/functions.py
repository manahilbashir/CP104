"""
------------------------------------------------------------------------
Functions
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-04-05"
------------------------------------------------------------------------
"""

import random 

def generate_matrix_num(rows, cols, low, high, value_type):
    """
    -------------------------------------------------------
    Generates a 2D list of numbers of the given type, 'float' or 'int'.
    (To generate random float number use random.uniform and to
    generate random integer number use random.randint)
    Use: matrix = generate_matrix_num(rows, cols, low, high, value_type)
    -------------------------------------------------------
    Parameters:
        rows - number of rows in the list (int > 0)
        cols - number of columns (int > 0)
        low - low value of range (float)
        high - high value of range (float > low)
        value_type - type of values in the list, 'float' or 'int' (str)
    Returns:
        matrix - a 2D list of random numbers (2D list of float/int)
    -------------------------------------------------------
    """
     # Creating a blank matrix for appending lists to
    matrix = []
    
    # Using a for loop inside a for loop to make rows and columns
    for i in range(rows):
        row = []
        
        for j in range(cols):
            # Checking if the value_type is 'float', 'int', or something else
            # If the value is something else, the value returned is always 0.
            if value_type == 'float':
                value = random.uniform(low, high)
                
            elif value_type == 'int':
                value = random.randint(low, high)
                
            else:
                value = 0
            
        # Appending the values to rows, then appending the whole row to the matrix
            row.append(value)
            
        matrix.append(row)
        
    return matrix

def generate_matrix_char(rows, cols):
    """
    -------------------------------------------------------
    Generates a 2D list of random lower case letter ('a' - 'z') values
    Use: matrix = generate_matrix_char(rows, cols)
    -------------------------------------------------------
    Parameters:
        rows - number of rows in the generated matrix (int > 0)
        cols - number of columns in the generated matrix (int > 0)
    Returns:
        matrix - a 2D list of random characters (2D list of str)
    -------------------------------------------------------
    """
    # Blank list for holding lists from the loop
    matrix = []
    
    # for loop inside a for loop to append lists to the matrix list
    for i in range(rows):
        row = []
        for j in range(cols):
            # random.choice() allows the code to select a part of a string randomly
            value = random.choice('abcdefghijklmnopqrstuvwxyz')
            
            # appending the values to the row list, then appending the row lists to the matrix
            row.append(value)
        
        matrix.append(row)
    
    return matrix

def words_to_matrix(word_list):
    """
    -------------------------------------------------------
    Generates a 2D list of character values from the given
    list of words. All words must be the same length.
    Use: matrix = words_to_matrix(word_list)
    -------------------------------------------------------
    Parameters:
        word_list - a list containing the words to be placed in
            the matrix (list of string)
    Returns:
        matrix - a 2D list of characters of the given words
         in word_list (2D list of string).
    -------------------------------------------------------
    """
    # Blank matrix
    matrix = []
    
    # Checking to see if list is empty
    if not word_list:
        matrix = ["no"]
    
    else:
        # Splits up each word in the list.
        for word in word_list:
            character = []
            
            for char in word:
                character.append(char)
                
            matrix.append(character)
    
    return matrix 

def matrix_stats(matrix):
    """
    -------------------------------------------------------
    Returns statistics on a 2D list.
        Use: smallest, largest, total, average = matrix_stats(matrix)
    -------------------------------------------------------
    Parameters:
        matrix - a 2D list of numbers (2D list of float/int)
    Returns:
        smallest - the smallest number in matrix (float/int)
        largest - the largest number in matrix (float/int)
        total - the total of the numbers in matrix (float/int)
        average - the average of numbers in matrix (float/int)
    -------------------------------------------------------
    """
     # Sets smallest, largest, and total variables
    smallest = float('inf')
    largest = float('-inf')
    total = 0
    
    if not matrix:
        smallest = 0
        largest = 0 
        total = 0
        average = 0
    
    else:
        # Looks for each number inside the lists inside the matrix
        for row in matrix:
            for num in row:
                if num < smallest:
                    smallest = num
                    
                if num > largest:
                    largest = num
                
                total += num
        
        # Counts how many items are in the matrix by multiplying the length of the matrix 
        # by the length of the first list in the matrix
        count = len(matrix) * len(matrix[0])
        
        average = total / count
    
    return smallest, largest, total, average

def matrix_scalar_multiply(matrix, num):
    """
    -------------------------------------------------------
    Update matrix by multiplying each element of matrix by num.
    Use: matrix_scalar_multiply(matrix, num)
    -------------------------------------------------------
    Parameters:
        matrix - the matrix to multiply (2D list of int/float)
        num - the number to multiply by (int/float)
    Returns:
        None
    ------------------------------------------------------
    """
    if not matrix:
        num = num
    
    else:
        rows = len(matrix)
        cols = len(matrix[0])
        
        for i in range(rows):
            for j in range(cols):
                matrix[i][j] = matrix[i][j] * num
        
    return