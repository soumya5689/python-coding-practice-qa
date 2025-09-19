class Solution:
    def maxSubArray(self, nums):
        max_sum = float('-inf')
        curr_sum = 0

        for num in nums:
            curr_sum += num
            if curr_sum > max_sum:
                max_sum = curr_sum
            if curr_sum < 0:
                curr_sum = 0
        return max_sum 
    

# Kadane's Algorithm

class Solution:
    def maxSubArray(self, nums):
        max_sum = float('-inf')
        curr_sum = 0

        for num in nums:
            curr_sum = max(num, curr_sum + num)
            max_sum = max(max_sum, curr_sum)
        return max_sum
    