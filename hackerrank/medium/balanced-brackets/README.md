# Balanced Brackets

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

A bracket is considered to be any one of the following characters: `(`, `)`, `{`, `}`, `[`, or `]`.	

Two brackets are considered to be a *matched pair* if the an opening bracket (i.e., `(`, `[`, or `{`) occurs to the left of a closing bracket (i.e., `)`, `]`, or `}`) *of the exact same type*. There are three types of matched pairs of brackets: `[]`, `{}`, and `()`.

A matching pair of brackets is *not balanced* if the set of brackets it encloses are not matched. For example, `{[(])}` is not balanced because the contents in between `{` and `}` are not balanced. The pair of square brackets encloses a single, unbalanced opening bracket, `(`, and the pair of parentheses encloses a single, unbalanced closing square bracket, `]`.

By this logic, we say a sequence of brackets is *balanced* if the following conditions are met:

- It contains no unmatched brackets.
- The subset of brackets enclosed within the confines of a matched pair of brackets  is also a matched pair of brackets.

Given $n$ strings of brackets, determine whether each sequence of brackets is balanced. If a string is balanced, return `YES`.  Otherwise, return `NO`.  

**Function Description**  

Complete the function *isBalanced* in the editor below.   

isBalanced has the following parameter(s):

- *string s*: a string of brackets   

**Returns**   

- *string:* either `YES` or `NO`  

**Input Format**

The first line contains a single integer $n$, the number of strings. 	
Each of the next $n$ lines contains a single string $s$, a sequence of brackets.

**Constraints**

- $1 \le n \le 10^3$  
- $1\le |s| \le 10^3$, where $|s|$ is the length of the sequence.  
- All chracters in the sequences &in; { **{**, **}**, **(**, **)**, **[**, **]** }.

**Output Format**

For each string, return `YES` or `NO`.

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-15T17:37:08.854Z  

```py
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

```

---

[View on HackerRank](https://www.hackerrank.com/challenges/balanced-brackets/problem)