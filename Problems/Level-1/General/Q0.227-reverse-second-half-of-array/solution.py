"""
Problem: Q0.227 - Reverse Second Half of Array
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-31
Language: python
"""

def reverse_second_half(arr):
    left=len(arr)//2
    right=len(arr)-1
    while left<right:
       arr[left],arr[right]=arr[right],arr[left]
       left+=1
       right-=1
n=int(input())
arr=list(map(int,input().split()))
reverse_second_half(arr)
print(*arr)
