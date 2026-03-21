#!/bin/python3
import math
import os
import random
import re
import sys

#
# Complete the 'mergeHighDefinitionIntervals' function below.
#
# The function is expected to return a 2D_INTEGER_ARRAY.
# The function accepts 2D_INTEGER_ARRAY intervals as parameter.
#

def mergeHighDefinitionIntervals(intervals: list[list[int]]) -> list[list[int]]:
    n = len(intervals)
    
    for i in range(0, n - 2):
        j = i + 1
        if intervals[i][1] > intervals[j][0]:
            intervals[i][1] = intervals[j][1]
            
            intervals.pop(j)
            
    return intervals

if __name__ == '__main__':
    intervals_rows = int(input().strip())
    intervals_columns = int(input().strip())

    intervals = []

    for _ in range(intervals_rows):
        intervals.append(list(map(int, input().rstrip().split())))

    result = mergeHighDefinitionIntervals(intervals)

    print('\n'.join([' '.join(map(str, x)) for x in result]))
