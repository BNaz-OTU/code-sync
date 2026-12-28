class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        size = len(grid) * len(grid)
        visit = set()
        visit2 = set()
        hashmap = {}
        final = [0, 0]

        for idx in range(size):
            visit.add(idx + 1)
        
        for row in range(len(grid)):
            for col in range(len(grid)):
                if (grid[row][col] in visit2):
                    final[0] = grid[row][col]
                
                else:
                    visit2.add(grid[row][col])
                    visit.remove(grid[row][col])
        
        final[-1] = visit.pop()
        return final