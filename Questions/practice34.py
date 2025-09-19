def insert_intervals(intervals, new_intervals):

    merged = []
    i= 0

    while i< len(intervals) and intervals[i][1] < new_intervals[0]:
        merged.append(intervals[i])
        i += 1

    while i < len(intervals) and intervals[i][0] <= new_intervals[1]:
        new_intervals[0] = min (new_intervals[0], intervals[i][0])
        new_intervals[1] = max (new_intervals[1], intervals[i][1])
        i += 1

    merged.append(new_intervals)

    while i < len(intervals):
        merged.append(intervals[i])
        i += 1

    return merged

intervals1 = [[1, 3], [6, 9]]
new_interval1 = [2, 5]
result1 = insert_intervals(intervals1, new_interval1)
print(result1)