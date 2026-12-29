class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        checked = dict()
        for i, n in enumerate(nums):
            nums_j = target - nums[i]
            if nums_j in checked:
                return [checked[nums_j],i]
            checked[n] = i
        return []
        