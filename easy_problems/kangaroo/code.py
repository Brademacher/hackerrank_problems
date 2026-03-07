#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'kangaroo' function below.
#
# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. INTEGER x1 = kangaroo 1 starting location
#  2. INTEGER v1 = kangaroo 1 movement
#  3. INTEGER x2 = kanagaroo 2 starting location
#  4. INTEGER v2 = kangaroo 2 movement
#

def kangaroo(x1, v1, x2, v2):
    # Write your code here
    if v1 <= v2:
        return "NO"
    elif (((x2 - x1) % (v1 - v2)) == 0):
        return "YES"
    else:
        return "NO"
        
####################   EXPLANATION OF SOLUTION   ###############
#                                                              #
#           Solution is O(1) time and space complexity         #
#                                                              #
# We know x1 starting location will always be behind x2 from   #
# the constraints. If the first kangaroo is slower than the    #
# second, it can never catch it, thus we return "NO". However, #
# if that isnt the case, we can do a simple check to see if    #
# the difference between the locations can ever be exactly     #
# divided by the difference of their velocities. If it can be, #
# we return "YES". If not, we return "NO".                     #
#                                                              #
################################################################

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    x1 = int(first_multiple_input[0])

    v1 = int(first_multiple_input[1])

    x2 = int(first_multiple_input[2])

    v2 = int(first_multiple_input[3])

    result = kangaroo(x1, v1, x2, v2)

    fptr.write(result + '\n')

    fptr.close()