# https://leetcode.com/problems/minimum-size-subarray-sum/description/

# Input: 
target = 7
nums = [2,3,1,2,4,3]
# Output: 2
# Explanation: The subarray [4,3] has the minimal length under the problem constraint.

i =0
j=0
anslen= float('inf')
curr_sum=0
for i in range(len(nums)):
    curr_sum = curr_sum + nums[i]

    while  curr_sum >= target:
        curr_len = i-j+1
        anslen =    min(anslen,curr_len)
        curr_sum = curr_sum - nums[j]
        j+=1

if anslen == float('inf'):
    print(0) 
else:
    print(anslen)