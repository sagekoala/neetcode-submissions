class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        # Sort the input list first to enable access to neg elems
        nums.sort()

        solution = []
        # 3 pointer, outter loop and 2-pointer within the loop
        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]: continue
            if nums[i] > 0: break

            L, R = i + 1, len(nums) - 1
            while L < R:
                check = nums[i] + nums[L] + nums[R]
                if check == 0:
                    while L < R and nums[L] == nums[L + 1]: L += 1
                    while L < R and nums[R] == nums[R - 1]: R -= 1
                    solution.append([nums[i], nums[L], nums[R]])
                    L += 1
                elif check > 0: R -= 1
                else: L += 1
        return solution
