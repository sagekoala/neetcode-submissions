class Solution:
    def largestUniqueNumber(self, nums: List[int]) -> int:
        
        frequency_map: Dict[int, int] = {}
        for num in nums:
            if not num in frequency_map:
                frequency_map[num] = 0
            frequency_map[num] += 1
        
        curr_max = -1
        for num in frequency_map:
            if frequency_map[num] == 1:
                curr_max = max(curr_max, num)

        return curr_max
