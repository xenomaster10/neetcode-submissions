class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        len1, len2 = len(nums1), len(nums2)
        i = j = 0
        median1 = median2 = 0

        for count in range((len1 + len2) // 2 - 1):
            if i == len1 - 1:
                j += 1
            elif j == len2 - 1:
                i += 1
            elif nums1[i] > nums2[j]:
                j += 1
            else:
                i += 1
        
        if (len1 + len2) % 2 == 0:
            return (nums1[i] + nums2[j]) / 2
        else:
            return min(nums1[i], nums2[j])