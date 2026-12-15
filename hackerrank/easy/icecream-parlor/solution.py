#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'icecreamParlor' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts following parameters:
#  1. INTEGER m
#  2. INTEGER_ARRAY arr
#

def icecreamParlor(m, arr):
    # Write your code here
    """
    n = len(arr)
    
    for i in range(n):
        for j in range(i+1, n):
            if arr[i] + arr[j] == m :
                return [i+1, j+1]
    return None
    """
    
    # on peut utiliser hash pour ce type de probleme
    seen = {}
    
    for i, x in enumerate(arr):
        complement = m - x
        if complement in seen :
            return [seen[complement] + 1 , i + 1] #+1 pour 1 indexing
        seen[x] =  i
        
    return None
            














if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        m = int(input().strip())

        n = int(input().strip())

        arr = list(map(int, input().rstrip().split()))

        result = icecreamParlor(m, arr)

        fptr.write(' '.join(map(str, result)))
        fptr.write('\n')

    fptr.close()
