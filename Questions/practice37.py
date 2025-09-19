class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        n = len(nums1)
        m = len(nums2)
        merged = []

        #copy nums1 to merged
        for i in range(n):
            merged.append(nums1[i])
        
        #copy nums2 to merged
        for i in range (m):
            merged.append(nums2[i])
        
        #sort
        merged.sort()

        #find median
        total = len(merged)
        if total % 2 == 1:
            return float(merged[total // 2])
        else:
            middle1 = merged[total // 2 - 1]
            middle2 = merged[total // 2]
            return (middle1 + middle2) / 2.0

