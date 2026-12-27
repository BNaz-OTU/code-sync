class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        final = []

        for idx in range(len(nums)):
            if idx > 0 and nums[idx] == nums[idx - 1]:
                continue
            
            left, right = idx + 1, len(nums) - 1

            while left < right:
                sumVal = nums[left] + nums[right] + nums[idx]
                
                if (sumVal == 0):
                    final.append([nums[idx], nums[left], nums[right]])
                    tempIdx = left

                    while left < right and nums[tempIdx] == nums[left]:
                        left += 1

                elif (sumVal > 0):
                    right -= 1
                
                else:
                    left += 1
                
        return final