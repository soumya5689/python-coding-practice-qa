def merge_interval(intervals):
    if not intervals:
        return []
    
    intervals.sort(key=lambda x: x[0])

    merged = [intervals[0]]

    for curr_start, curr_end in intervals[1:]:
        prev_start, prev_end = merged[-1]
        if curr_start <= prev_end:
            merged[-1][1] = max(prev_end, curr_end)
        else:
            merged.append([curr_start, curr_end])
    
    return merged

intervals = [[1, 3], [2, 6], [8,10], [15, 18]]
print(merge_interval(intervals))
