# #  povit | Equilibrium point | Balance point


# class Povit:

#     def povitIndex(self,nums:list[int]) -> int:
#         n = len(nums)
#         psum = [0] * n
#         psum[0] = nums[0]

#         for i in range(1,n):
#             psum[i] = psum[i-1] + nums[i]

#         print(psum)

#         lsum=0
#         rsum=0

#         for k in range(n):

#             if k==0:
#                 lsum=0
#                 rsum= psum[ n-1] + psum[0]
#             else:
#                 lsum = psum[k -1]
#                 rsum = psum[n-1] + psum[k]

#         if lsum== rsum:
#             return k
#         return -1
        



        






# Input: 
# obj = Povit()
# # nums = [1,7,3,6,5,6]
# nums = [-7,1,5,2,-4,3,0]

# result = obj.povitIndex(nums)
# print(result)

# Output: 3
# Explanation:
# The pivot index is 3.
# Left sum = nums[0] + nums[1] + nums[2] = 1 + 7 + 3 = 11
# Right sum = nums[4] + nums[5] = 5 + 6 = 11

# print(obj)

def sumrange(nums,start,end):
    total=0
    for k in range(start,end):
        total = total + nums[k]
    return total

def brutforce(nums):
    n = len(nums)
    for i in range(n):
        leftsum = sumrange(nums,0,i)
        rightsum = sumrange(nums,i+1,n)
        if (leftsum == rightsum):
            return i
    return -1


print(brutforce([1,7,3,6,5,6]))

