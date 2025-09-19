class Solution:
    def threeSum(self, nums):
        if not nums or len(nums) < 3:
            return []
        
        nums.sort()

        result_set = set()
        n = len(nums)

        for i in range (n-2):
            left = i+1
            right = n-1

            while left < right:
                sum = nums[i] + nums[left] + nums[right]
                if sum == 0:
                    result_set.add((nums[i], nums[left], nums[right]))
                    left += 1
                    right -= 1
                elif sum <0:
                    left +=1
                else:
                    right -=1
        return [list(trip) for trip in result_set]        