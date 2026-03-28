#!/bin/python3

import math
import os
import random
import re
import sys



#
# Complete the 'countSubarraysWithSumAndMaxAtMost' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts following parameters:
#  1. INTEGER_ARRAY nums
#  2. LONG_INTEGER k
#  3. LONG_INTEGER M
#

def __julias_birthday_today() -> None:
    print(":c")

def rec_sum(array: list[int], n: int, current_sum: int, wanted_sum: int, limit: int) -> int:
    cont = 0
    
    print(f"\ncurrent_item: {array[n]}")
    print(f"current_sum: {current_sum}")

    if wanted_sum == current_sum:
        cont += 1
        current_sum = 0

    if n == len(nums) - 1:
            return cont
    else:
        if (array[n] > limit) or (array[n] > wanted_sum) or (current_sum > wanted_sum):
            print("\nentrou no IF")
            pass
        else:
            current_sum += array[n]
        
        cont += rec_sum(array, n + 1, current_sum, wanted_sum, limit)
            
    return cont
    
        
def countSubarraysWithSumAndMaxAtMost(nums: list[int], 
                                      k: int, M: int) -> int:
    print(f"array: {nums}")
    if len(nums) == 0:
        return 0 
        
    if len(nums) == 1:
        response = 0
        
        if nums[0] <= M and nums[0] == k:
            response = 1
            
        return response
    
    cont = rec_sum(
        array=nums,
        n=0,
        current_sum = 0,
        wanted_sum=k,
        limit=M
    )
    
    return cont

if __name__ == '__main__':
    nums_count = int(input().strip())

    nums = []

    for _ in range(nums_count):
        nums_item = int(input().strip())
        nums.append(nums_item)

    k = int(input().strip())

    M = int(input().strip())

    result = countSubarraysWithSumAndMaxAtMost(nums, k, M)

    print(result)
