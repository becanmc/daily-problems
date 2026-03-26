#!/bin/python3
import math
import os
import random
import re
import sys

#
# Complete the 'isAlphabeticPalindrome' function below.
#
# The function is expected to return a BOOLEAN.
# The function accepts STRING code as parameter.
#

def __treat_code(string: str) -> list[str]:
    new_array = []
    
    for car in string:
        try:
            int(car)
        except ValueError:
            new_array.append(car)

    return new_array

def __is_palindrome(array: list[str]) -> bool:
    reversed_array = array[::-1]

    return array == reversed_array

def isAlphabeticPalindrome(code: str) -> int: 
    treated_code = __treat_code(code)
    
    return 1 if __is_palindrome(treated_code) else 0
    
if __name__ == '__main__':
    code = input()

    result = isAlphabeticPalindrome(code)

    print(int(result))
