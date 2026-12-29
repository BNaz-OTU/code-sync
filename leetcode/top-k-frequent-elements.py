class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        heap = []
        final = []
        hashmap = {}

        for num in nums:
            if num not in hashmap:
                hashmap[num] = 0
            
            hashmap[num] += 1
        
        for key, value in hashmap.items():
            heappush(heap, [-value, key])
        
        while k > 0:
            _, val = heappop(heap)
            final.append(val)
            
            k -= 1
        
        return final