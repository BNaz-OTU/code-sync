class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        hashmap = {}
        heap = []
        final = []

        for num in nums:
            if num not in hashmap:
                hashmap[num] = 0
            
            hashmap[num] += 1
        
        for key, val in hashmap.items():
            heappush(heap, [-val, key])
        
        while k > 0:
            k -= 1
            _, num = heappop(heap)
            final.append(num)
        
        return final