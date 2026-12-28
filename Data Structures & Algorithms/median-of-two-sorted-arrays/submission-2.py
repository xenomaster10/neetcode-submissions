class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        len1, len2 = len(nums1), len(nums2)
        i = j = 0
        prev, curr = 0, 0

        for count in range((len1 + len2) // 2 + 1):
            print("count", count)
            prev = curr
            print(prev)
            if i >= len1 - 1 and j < len2 - 1:
                curr = nums2[j]
                j += 1
            elif j >= len2 - 1 and i < len1 - 1:
                curr = nums1[i]
                i += 1
            elif nums1[i] > nums2[j]:
                curr = nums2[j]
                j += 1
            else:
                curr = nums1[i]
                i += 1
            print(curr)
            print(i, j)

        
        if (len1 + len2) % 2 == 0:
            return (prev + curr) / 2
        else:
            return curr