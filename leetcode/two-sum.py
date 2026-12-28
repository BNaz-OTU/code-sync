class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hashmap = {}

        for idx, val in enumerate(nums):
            diff = target - val

            if diff in hashmap:
                return [hashmap[diff], idx]
            
            hashmap[val] = idx