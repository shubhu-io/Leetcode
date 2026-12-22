class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        if len(nums1) > len(nums2): nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        l, r = 0, m
        while l <= r:
            i = (l+r)//2; j = (m+n+1)//2-i
            l1 = nums1[i-1] if i else -10**18
            r1 = nums1[i] if i<m else 10**18
            l2 = nums2[j-1] if j else -10**18
            r2 = nums2[j] if j<n else 10**18
            if l1 > r2: r = i - 1
            elif l2 > r1: l = i + 1
            else: return float(max(l1,l2)) if (m+n)%2 else (max(l1,l2)+min(r1,r2))/2                                                                                                             