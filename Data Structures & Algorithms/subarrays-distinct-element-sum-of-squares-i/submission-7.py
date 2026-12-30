class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        
        result = 0
        for i in range(len(nums)):
            tmp_set = set()
            for j in range(i, len(nums)):
                tmp_set.add(nums[j])
                distinct = len(tmp_set)
                result += distinct*distinct
        return result
            