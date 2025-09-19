def smaller_number_than_current(nums):
    bucket = [0] * 102

    for num in nums:
        bucket[num] += 1
    
    for i in range(1, len(bucket)):
        bucket[i] += bucket[i-1]

    
    result = [0] * len(nums)
    for i in range (len(nums)):
        if nums[i] == 0:
            result[i] = 0
        else:
            result[i] = bucket[nums[i] -1]
    
    return result

nums = [8, 1, 2, 2, 3]
res = smaller_number_than_current(nums)

for num in res:
    print(num)