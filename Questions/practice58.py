#Merge Intervals

class Solution:
    def merge(self, intervals):
        if not intervals:
            return []
        intervals.sort(key = lambda x: x[0])
        merged = []
        prev = intervals[0]

        for i in range(1, len(intervals)):
            curr = intervals[i]

            if curr[0] <= prev[1]:
                prev[1] = max(prev[1], curr[1])
            else:
                merged.append(prev)
                prev = curr
        
        merged.append(prev)
        return merged

    