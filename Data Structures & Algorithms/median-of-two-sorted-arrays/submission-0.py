class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        def search(nums1, nums2):
            while l <= r:
                middle = (l + r) // 2
                x = half - middle
                if nums1[middle] > nums2[x + 1]:
                    r = middle - 1
                else:
                    l = middle + 1

            return l

        n, m = len(nums1), len(nums2)
        half = (n + m) // 2
        l, r = 0, min(n,m) -1
        if r == n:
            res = search(nums1, nums2)
        else:
            res = search(nums2, nums1)

