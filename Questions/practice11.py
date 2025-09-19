def next_greater_element(nums1, nums2):
    next_greater = {}
    stack = []
    for num in nums2:
        while stack and stack[-1] < num:
            next_greater[stack.pop()] = num
        stack.append(num)
    return [next_greater.get(num, -1) for num in nums1]

nums1 = [4, 1, 2]
nums2 = [1, 3, 4, 2] 
print(next_greater_element(nums1, nums2))