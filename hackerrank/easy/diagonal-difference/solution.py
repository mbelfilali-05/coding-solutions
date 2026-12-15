#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'diagonalDifference' function below.
#
# The function is expected to return an INTEGER.
# The function accepts 2D_INTEGER_ARRAY arr as parameter.
#

def diagonalDifference(arr):
    # Write your code here
    n = len(arr)
    diag = 0
    somme_diag2 = 0
    difference = 0
    
    for i in range(n):
        diag += arr[i][i]
        somme_diag2 += arr[i][n-1-i] 
        #car pour calculer la somme de la 2eme diagonale, on a i+j = n-1 donc j = n-1-i
    difference = abs(diag-somme_diag2)
    
    return difference
    
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    arr = []

    for _ in range(n):
        arr.append(list(map(int, input().rstrip().split())))

    result = diagonalDifference(arr)

    fptr.write(str(result) + '\n')

    fptr.close()
