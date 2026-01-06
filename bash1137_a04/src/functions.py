"""
------------------------------------------------------------------------
Functions
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-27"
------------------------------------------------------------------------
"""
def day_of_the_week(day_num):
    """
    -------------------------------------------------------
    Returns the name of a day of the week given an integer day number.
    Day 1 is "Sunday", day 7 is "Saturday".
    Returns "Error" if the number is not valid.
    Use: day = day_of_the_week(day_num)
    -------------------------------------------------------
    Parameters:
        day_num - day number (1 <= int <= 7)
    Returns:
        day - name of a day of the week (str)
    ------------------------------------------------------
    """
    if day_num == 1:
        day = "Sunday"
    elif day_num == 2:
        day = "Monday"
    elif day_num == 3:
        day = "Tuesday"
    elif day_num == 4:
        day = "Wednesday"
    elif day_num == 5:
        day = "Thursday"
    elif day_num == 6:
        day = "Friday"
    elif day_num == 7:
        day = "Saturday"
    else:
        day = "Not defined"
         
    return day

def pollution_level(air_quality_index):
    """
    -------------------------------------------------------
    Returns the pollution level given an AQI (Air Quality Index):
        "Good" - 0 to 50 AQI
        "Moderate" - 51 - 100 AQI
        "Unhealthy for Sensitive Groups" - 101 - 150 AQI
        "Unhealthy" - 151 - 200 AQI
        "Very Unhealthy" - 201 - 300 AQI
        "Hazardous" - 300+ AQI
    Returns "Error" if air_quality_index is negative.
    Use: pollution = pollution_level(air_quality_index)
    -------------------------------------------------------
    Parameters:
        air_quality_index - Air Quality Index (int)
    Returns:
        pollution - name of pollution level (str)
    ------------------------------------------------------
    """
    if air_quality_index < 0:
        pollution =  "Error"
    elif air_quality_index <= 50:
        pollution = "Good"
    elif air_quality_index <= 100:
        pollution = "Moderate"
    elif air_quality_index <= 150:
        pollution = "Unhealthy for Sensitive Groups"
    elif air_quality_index <= 200:
        pollution = "Unhealthy"
    elif air_quality_index <= 300:
        pollution = "Very Unhealthy"
    else:
        pollution = "Hazardous"
    return pollution

def largest_product(val1, val2, val3):
    """
    -------------------------------------------------------
    Returns the product of the two largest values of
    val1, val2, and val3.
    Use: product = largest_product(val1, val2, val3)
    -------------------------------------------------------
    Parameters:
        val1 - a number (float)
        val2 - a number (float)
        val3 - a number (float)
    Returns:
        product - the product of the two largest values of
            val1, val2, and val3 (float)
    ------------------------------------------------------
    """
    if val1 >= val2 and val1 >= val3:
        largest = val1
        if val2 >= val3:
            second_largest = val2
        else:
            second_largest = val3
    elif val2 >= val1 and val2 >= val3:
        largest = val2
        if val1 >= val3:
            second_largest = val1
        else:
            second_largest = val3
    else:
        largest = val3
        if val1 >= val2:
            second_largest = val1
        else:
            second_largest = val2
    
    product = largest * second_largest
    return float(product)

def colour_mix(rgb_colour1, rgb_colour2):
    """
    -------------------------------------------------------
    Determines the secondary rgb_colour from mixing two primary
    RGB (Red, Green, Blue) colours. The order of the colours
    is *not* significant.
    Returns "Error" if any of the rgb_colour parameter(s) are invalid.
        "red" + "blue": "fuchsia"
        "red" + "green": "yellow"
        "green" + "blue": "aqua"
        "red" + "red": "red"
        "blue" + "blue": "blue"
        "green" + "green": "green"
    Use: rgb_colour = colour_mix(rgb_colour1, rgb_colour2)
    -------------------------------------------------------
    Parameters:
        rgb_colour1 - a primary RGB rgb_colour (str)
        rgb_colour2 - a primary RGB rgb_colour (str)
    Returns:
        rgb_colour - a secondary RGB rgb_colour (str)
    -------------------------------------------------------
    """
    result = "Error"
    
    if rgb_colour1 == "red" and rgb_colour2 == "blue" or rgb_colour1 == "blue" and rgb_colour2 == "red":
        result = "fuchsia"
    elif rgb_colour1 == "red" and rgb_colour2 == "green" or rgb_colour1 == "green" and rgb_colour2 == "red":
        result = "yellow"
    elif rgb_colour1 == "green" and rgb_colour2 == "blue" or rgb_colour1 == "blue" and rgb_colour2 == "green":
        result = "aqua"
    elif rgb_colour1 == "red" and rgb_colour2 == "red":
        result = "red"
    elif rgb_colour1 == "blue" and rgb_colour2 == "blue":
        result = "blue"
    elif rgb_colour1 == "green" and rgb_colour2 == "green":
        result = "green"
    
    return result

def yee_ha(number):
    """
    -------------------------------------------------------
    Determines the response based on whether the number is 
    divisible by 3, 7, both, or neither.
    Parameters:
        number (int): The number to evaluate.
        Use: result = yee_ha(number)
    Returns:
        str: One of the following strings:
            - "Yee" if the number is evenly divisible by 3.
            - "Ha" if the number is evenly divisible by 7.
            - "Yee Ha" if the number is evenly divisible by both 3 and 7.
            - "Nada" if the number is not divisible by 3 or 7.
    -------------------------------------------------------
    """
    if number % 3 == 0 and number % 7 == 0:
        result = "Yee Ha"
    elif number % 3 == 0:
        result = "Yee"
    elif number % 7 == 0:
        result = "Ha"
    else:
        result = "Nada"
    
    return result 


