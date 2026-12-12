# https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/description/
#  leeet code 167

# Input: 
numbers = [2,7,11,15]
target = 9
# Output: [1,2]
index=[]

# for i in range(len(numbers)):

#     sum = 0
#     for j in range(i+1,len(numbers)):
#         currentSum = numbers[i] + numbers[j]
#         if(currentSum == target):
#             index.append([i+1,j+1])


#         # print(currentSum)
#         # print(index)
# print(index)

# optimize 

n = len(numbers) -1
start =0
end =n
for i in range(n):

    current_sum = numbers[start] + numbers[end]
    if current_sum < target:
        start += 1
    elif current_sum > target:
        end -= 1
    else:
        index.append([start +1 , end +1])

print(index)
