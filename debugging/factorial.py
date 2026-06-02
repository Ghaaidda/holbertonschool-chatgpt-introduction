#!/usr/bin/python3
"""
prompt: Add the comments to this code.
You should have 3 sections: 
function description, parameters and returns.
"""

import sys

def factorial(n):
    """
    Function Description:
        Calculates the factorial of a non-negative integer using recursion.

    Parameters:
        n (int): The non-negative integer whose factorial is to be calculated.

    Returns:
        int: The factorial of n.
    """
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

f = factorial(int(sys.argv[1]))
print(f)
