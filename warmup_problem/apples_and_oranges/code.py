#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'countApplesAndOranges' function below.
#
# The function accepts following parameters:
#  1. INTEGER s starting point for house
#  2. INTEGER t ending point for house
#  3. INTEGER a apple tree
#  4. INTEGER b orange tree
#  5. INTEGER_ARRAY apples
#  6. INTEGER_ARRAY oranges
#
# Apples must move in a positive direction to hit the house
# Oranges must move in a negative direction to hit the house
#
# Return first number of apples that hit the house on own line
# then number of oranges that hit the house on own line as well

def countApplesAndOranges(s, t, a, b, apples, oranges):
    appleCount = 0
    orangeCount = 0
    
    # Handling Apples
    for apple in apples:
        location = a + apple
        if (((a + apple) >= s) and ((a + apple) <= t)):
            appleCount += 1
    
    #Handling Oranges
    for orange in oranges:
        location = b + orange
        if orange >= 0:
            continue
        elif (((b + orange) >= s) and ((b + orange <= t))):
            orangeCount += 1
            
    print(appleCount)
    print(orangeCount)

if __name__ == '__main__':
    first_multiple_input = input().rstrip().split()

    s = int(first_multiple_input[0])

    t = int(first_multiple_input[1])

    second_multiple_input = input().rstrip().split()

    a = int(second_multiple_input[0])

    b = int(second_multiple_input[1])

    third_multiple_input = input().rstrip().split()

    m = int(third_multiple_input[0])

    n = int(third_multiple_input[1])

    apples = list(map(int, input().rstrip().split()))

    oranges = list(map(int, input().rstrip().split()))

    countApplesAndOranges(s, t, a, b, apples, oranges)
