class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        len1, len2 = len(nums1), len(nums2)
        i = j = 0
        prev, curr = 0, 0

        for count in range((len1 + len2) // 2 + 1):
            prev = curr
            if i < len1 and (j >= len2 or nums1[i] <= nums2[j]):
                curr = nums1[i]
                i += 1
            else:
                curr = nums2[j]
                j += 1

        if (len1 + len2) % 2 == 0:
            return (prev + curr) / 2
        else:
            return curr
