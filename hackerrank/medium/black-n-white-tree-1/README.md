# Time Conversion

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Nikita is making a graph as a birthday gift for her boyfriend, a fellow programmer! She drew an undirected connected graph with $N$ nodes numbered from $1$ to $N$ in her notebook.

Each node is shaded in either *white* or *black*. We define $n_W$ to be the number of white nodes, and $n_B$ to be the number of black nodes. The graph is drawn in such a way that:

* No $2$ adjacent nodes have same coloring.
* The value of $|n_W - n_B|$, which we'll call $D$, is minimal.

Nikita's mischievous little brother erased some of the edges and all of the coloring from her graph! As a result, the graph is now decomposed into one or more components. Because you're her best friend, you've decided to help her reconstruct the graph by adding $K$ edges such that the aforementioned graph properties hold true.

Given the decomposed graph, construct and shade a valid connected graph such that the difference $|n_W - n_B|$ between its shaded nodes is minimal.

**Input Format**

The first line contains $2$ space-separated integers, $N$ (the number of nodes in the original graph) and $M$ (the number of edges in the decomposed graph), respectively. 	
The $M$ subsequent lines each contain $2$ space-separated integers, $u$ and $v$, describing a bidirectional edge between nodes $u$ and $v$ in the decomposed graph.

**Constraints**

* $1 \le N \le 2 \times 10^5$
* $0 \le M \le min(5 \times 10^5, \frac{N \times (N-1)}{2})$
* It is guaranteed that every edge will be between $2$ distinct nodes, and there will never be more than $1$ edge between any $2$ nodes.
* Your answer *must* meet the following criteria:
	* The graph is connected and no $2$ adjacent nodes have the same coloring.
	* The value of $|n_B-n_W|$ is minimal.
	* $K \le 2 \times 10^5$

**Output Format**

You must have $K+1$ lines of output. 
The first line contains $2$ space-separated integers: $D$ (the minimum possible value of $|n_B-n_W|$) and $K$ (the number of edges you've added to the graph), respectively. 	
Each of the $K$ subsequent lines contains $2$ space-separated integers, $u$ and $v$, describing a newly-added bidirectional edge in your final graph (i.e.: new edge $u \leftrightarrow v$). 

You may print *any* $1$ of the possible reconstructions of Nikita's graph such that the value of $D$ in the reconstructed shaded graph is minimal.

**Sample Input 0**
     
     8 8
     1 2
     2 3
     3 4
     4 1
     1 5
     2 6
     3 7
     4 8
 
 **Sample output 0**

	0 0
 
 **Sample Input 1**
 
     8 6
     1 2
     3 4
     3 5
     3 6
     3 7
     3 8
 
 **Sample Output 1**
 	
    4 1
    1 5
 
 **Sample Input 2**
     
     5 4
     1 2
     2 3
     3 4
     4 1
 
 **Sample Output 2**
  
      1 2
      2 5
      4 5

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-04T12:10:19.214Z  

```py
#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'timeConversion' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING s as parameter.
#

def timeConversion(s):
    # Write your code here
    hour = int(s[0:2]) % 12
    
    if s.endswith("PM"):
        hour += 12
            
    return f"{hour:02d}" + s[2:8]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s = input()

    result = timeConversion(s)

    fptr.write(result + '\n')

    fptr.close()

```

---

[View on HackerRank](https://www.hackerrank.com/challenges/black-n-white-tree-1/problem)