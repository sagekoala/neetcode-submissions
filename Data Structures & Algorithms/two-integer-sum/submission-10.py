class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # store num : index
        hashMap= {}
        for i in range(len(nums)):
            check = target - nums[i]
            if check in hashMap:
                return [hashMap[check], i]
            hashMap[nums[i]] = i
        return []