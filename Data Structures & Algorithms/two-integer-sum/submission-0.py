class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hMap = dict()
        for i, num in enumerate(nums):
            if (hMap.get(num) != None):
                return [hMap.get(num), i]
            hMap[target - num] = i
        
        return []