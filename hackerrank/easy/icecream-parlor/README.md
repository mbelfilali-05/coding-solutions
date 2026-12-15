# Ice Cream Parlor

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Two friends like to pool their money and go to the ice cream parlor.  They always choose two distinct flavors and they spend all of their money.

Given a list of prices for the flavors of ice cream, select the two that will cost all of the money they have.  

**Example**. 
$m = 6$
$cost = [1, 3, 4, 5, 6]$

The two flavors that cost $1$ and $5$ meet the criteria.  Using $1$-based indexing, they are at indices $1$ and $4$.  

**Function Description**

Complete the *icecreamParlor* function in the editor below.    

icecreamParlor has the following parameter(s):  

- *int m:* the amount of money they have to spend  
- *int cost[n]:* the cost of each flavor of ice cream  

**Returns**   

- *int[2]:*  the indices of the prices of the two flavors they buy, sorted ascending 

**Input Format**

The first line contains an integer, $t$, the number of trips to the ice cream parlor.   The next $t$ sets of lines each describe a visit.  

Each trip is described as follows:

1. The integer $m$, the amount of money they have pooled. 
2. The integer $n$, the number of flavors offered at the time. 
3. $n$ space-separated integers denoting the cost of each flavor: $cost[cost[1], cost[2],\ldots,cost[n]]$.  

**Note**:  The index within the cost array represents the flavor of the ice cream purchased.  

**Constraints**

- $1 \le t \le 50$  
- $2 \le m \le 10^4$   
- $2 \le n \le 10^4$   
- $1 \le cost[i] \le 10^4$, &forall; $i \in [1, n]$   
- There will always be a unique solution.

**Output Format**

## Solution

**Language:** Python  
**Runtime:** .
 s  
**Memory:** N/A  
**Submitted:** 2026-12-15T17:02:22.846Z  

```py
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

```

---

[View on HackerRank](https://www.hackerrank.com/challenges/icecream-parlor/problem)