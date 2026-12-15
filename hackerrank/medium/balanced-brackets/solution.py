#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'isBalanced' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING s as parameter.
#

def isBalanced(s):
    # Write your code here
    stack = []
    
    pairs = {
        ')':'(',
        '}':'{',
        ']':'['
    }
    
    for char in s :
        if char in "([{":
            stack.append(char)
        else:
            if not stack :
                return "NO"
            if stack[-1] != pairs[char]:
                return "NO"
                
            stack.pop()
    if stack : 
        return "NO" #we need stack to be empty in the end of the loop to be YES
    
    return "YES"
    
    
    
    
    
    
    
    
    
    
    

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        s = input()

        result = isBalanced(s)

        fptr.write(result + '\n')

    fptr.close()
