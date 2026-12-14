class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        res = []
        l = 0
        r = 0
        while l < m and r < n:
            if nums1[l] > nums2[r]:
                res.append(nums2[r])
                r += 1
            else:
                res.append(nums1[l])
                l += 1
        res.extend(nums2[r:])
        res.extend(nums1[l:m])
        nums1[:] = res
        #only thing left to do is to repace it to nums1 and return that
