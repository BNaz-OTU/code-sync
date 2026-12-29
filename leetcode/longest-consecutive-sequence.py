class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        seen = set(nums)
        count = 0

        for num in seen:
            if ((num - 1) not in seen):
                checker = num
                tempCount = 0

                while checker in seen:
                    tempCount += 1
                    checker += 1
                
                count = max(count, tempCount)

        return count