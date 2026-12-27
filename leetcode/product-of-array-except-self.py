class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        nums_forw = [1] * (len(nums) + 1)
        nums_back = [1] * (len(nums) + 1)
        final = []

        for idx in range(len(nums)):
            nums_forw[idx + 1] = nums_forw[idx] * nums[idx]
        
        r_nums = nums[::-1]
        for idx in range(len(nums)):
            nums_back[idx + 1] = nums_back[idx] * r_nums[idx]
        
        nums_back2 = nums_back[::-1]
        for idx in range(len(nums)):
            final.append(nums_forw[idx] * nums_back2[idx + 1])

        return final