#!/usr/bin/python3
#prompt: debug code
import sys

def factorial(n):
    result = 1
    while n > 1:
        result *= n
        n -= 1 #fix: update n to avoid infinit loop
    return result

f = factorial(int(sys.argv[1]))
print(f)
