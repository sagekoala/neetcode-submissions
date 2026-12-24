class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        # hashSet -- iterate through the list once, O(n)
        # check if value in hashSet O(1), if not add, if yes return True
        hashSet = set()
        for num in nums:
            if num in hashSet:
                return True
            hashSet.add(num)
        
        return False