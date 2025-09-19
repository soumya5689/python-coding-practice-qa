class Solution:
    def searchRange(self, nums, target):
        ans = [-1, -1]
        start = self.search(nums, target, True)
        end = self.search(nums, target, False)

        ans[0] = start
        ans[1] = end

        return ans
    def search(self, nums, target, findIndex):
            ans = -1
            s = 0
            e = len(nums) - 1

            while s <= e:
                mid = s + (e-s)//2
                if target > nums[mid]:
                    s = mid + 1
                elif target < nums[mid]:
                    e = mid - 1
                else:
                    ans = mid
                    if findIndex:
                        e = mid - 1
                    else:
                        s = mid + 1
            return ans
                
                      

