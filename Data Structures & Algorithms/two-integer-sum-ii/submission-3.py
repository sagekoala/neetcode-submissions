class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Two pointer solution
        L, R = 0, len(numbers) - 1
        while L < R:
            check = numbers[L] + numbers[R]
            if target < check:
                R -= 1
            elif target > check:
                L += 1
            else: return [L+1, R+1]
        return []