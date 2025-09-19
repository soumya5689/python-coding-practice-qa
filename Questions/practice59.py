class Solution:
    def insert(self, intervals, newInterval):
        intervals.append(newInterval)

        intervals.sort(key = lambda x: x[0])

        res = []
        current = intervals[0]

        for i in range(1, len(intervals)):
            interval = intervals[i]

            if current[1] >= intervals[0]:
                current[1] = max(current[1], interval[1])
            else:
                res.append(current)
                current = interval
        res.append(current)
        return res