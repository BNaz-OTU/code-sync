class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        final = []
        final.append(intervals[0])

        for start, end in intervals[1:]:
            prev = final[-1][-1]

            if (start <= prev):
                final[-1][-1] = max(prev, end)
            
            else:
                final.append([start, end])
        
        return final