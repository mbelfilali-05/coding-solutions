# Pairs

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array of integers and a target value, determine the number of pairs of array elements that have a difference equal to the target value.  

**Example**   
$k = 1$  
$arr = [1, 2, 3, 4]$   

There are three values that differ by $k = 1$: $2-1 = 1$, $3-2 = 1$, and $4-3 = 1$.  Return $3$.  

**Function Description**

Complete the *pairs* function below.   

pairs has the following parameter(s):

- *int k:* an integer, the target difference
- *int arr[n]:* an array of integers   

**Returns**   

- *int:* the number of pairs that satisfy the criterion


**Input Format**

The first line contains two space-separated integers $n$ and $k$, the size of $arr$ and the target value.     
The second line contains $n$ space-separated integers of the array $arr$.
  

    

**Constraints**

- $2 \le n \le 10^5$  
- $0 \lt k \lt 10^9$  
- $0 \lt arr[i] \lt 2^{31} - 1$    
- each integer $arr[i]$ will be unique

**Output Format**

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-15T17:12:49.651Z  

```py
#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'pairs' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER k
#  2. INTEGER_ARRAY arr
#

def pairs(k, arr):
    # Write your code here
    values = set(arr)
    count = 0
    
    for x in values:    
        # y-x = k donc y = x+k    
        if x + k in values: 
            count += 1 
    return count 
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    arr = list(map(int, input().rstrip().split()))

    result = pairs(k, arr)

    fptr.write(str(result) + '\n')

    fptr.close()

```

---

[View on HackerRank](https://www.hackerrank.com/challenges/pairs/problem)