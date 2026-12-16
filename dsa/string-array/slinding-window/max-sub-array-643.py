# https://leetcode.com/problems/maximum-average-subarray-i/description/

# Input: 
nums = [1,12,-5,-6,50,3]
k = 4
n = len(nums)
# Output: 12.75000
# Explanation: Maximum average is (12 - 5 - 6 + 50) / 4 = 51 / 4 = 12.75

current_sum = sum(nums[:k]) 
max_sum = current_sum

for i in range(k,n):
    current_sum = current_sum + nums[i] - nums[i-k]


    max_sum = max(current_sum,max_sum)

print(max_sum/4)
