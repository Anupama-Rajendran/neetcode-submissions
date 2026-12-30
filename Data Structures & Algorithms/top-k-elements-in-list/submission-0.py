from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = Counter(nums)
        num_key = [key for key, value in sorted(frequency.items(), key=lambda item:item[1], reverse =True)]
        return num_key[:k]