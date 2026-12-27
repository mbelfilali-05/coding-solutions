# Weather Observation Station 11

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Query the list of *CITY* names from **STATION** that either do not start with vowels or do not end with vowels. Your result cannot contain duplicates.

**Input Format**

The **STATION** table is described as follows:

<img src="https://s3.amazonaws.com/hr-challenge-images/9336/1449345840-5f0a551030-Station.jpg" title="Station.jpg" />

where *LAT\_N* is the northern latitude and *LONG\_W* is the western longitude. 

**Output Format**

## Solution

**Language:** SQL  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-27T12:26:47.025Z  

```sql
/*
Enter your query here.
*/
SELECT DISTINCT CITY FROM STATION
WHERE NOT LOWER(RIGHT(CITY,1)) IN ('a','e','i','o','u') 
    OR NOT LOWER(LEFT(CITY,1)) IN ('a','e','i','o','u') 
;

```

---

[View on HackerRank](https://www.hackerrank.com/challenges/weather-observation-station-11/problem)