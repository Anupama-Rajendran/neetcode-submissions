import ast
from typing import List

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        unique_value = set()
       
        for n in nums:
            if n in unique_value:
                return True
            unique_value.add(n)
        
        return False


