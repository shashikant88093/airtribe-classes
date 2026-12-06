# 303 leetcode 

from typing import List
class NumArray:

    def __init__(self,nums=List):
        self.arr = nums
        self.psum = [0] * len(nums)
        self.psum[0]= nums[0]
        for i in range(1,len(nums)):
            self.psum[i] = self.psum[i-1] + nums[i]


    def SumRange(self,left,right):
        print(left,right)
        print(self.psum[right])
        print(self.psum[left -1])

        if left == 0:
           return self.psum[right]
        return self.psum[right] - self.psum[left-1]



obj = NumArray([-2,0,3,-5,2,-1])

result = obj.SumRange(0,2)

print(result)



