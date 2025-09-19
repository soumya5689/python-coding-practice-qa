from collections import Counter
import heapq

def topKfrequent(nums, k):
    count = Counter(nums)
    return heapq.nlargest(k, count.keys(), key = count.get)

nums = [1, 1, 1, 2, 2, 3]
k = 2
print(topKfrequent(nums, k))