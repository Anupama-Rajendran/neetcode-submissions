import math

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l = len(nums)
        output = [1]*l

        prefix = 1
        for i in range(l):
            output[i] = prefix  #output [1, -1, 0, 0, 0]
            prefix *= nums[i]   # prefix: 1 -> -1 -> 0 -> 0 -> 0

        suffix = 1
        for i in range(l-1,-1, -1):
            output[i] *= suffix  #output [0,-6 ,0, 0,0]
            suffix *= nums[i]   #suffix: 1-> 3-> 6-> 6->0 

        return output
          