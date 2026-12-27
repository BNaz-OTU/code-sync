class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        theSet = set()

        for num in nums:
            if num in theSet:
                return True
            
            theSet.add(num)
        
        return False