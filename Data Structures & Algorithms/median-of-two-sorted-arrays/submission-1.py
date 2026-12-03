class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1)>len(nums2):
            nums1, nums2 = nums2, nums1
        low = 0
        high = len(nums1)
        left_partition = (len(nums1)+len(nums2)+1)//2
        while low<=high:
            mid1 = (low+high)//2
            mid2 = left_partition-mid1
            if mid1 == 0:
                left1 = float("-inf")
            else:
                left1 = nums1[mid1-1]
            if mid1 == len(nums1):
                right1 = float("inf")
            else:
                right1 = nums1[mid1]
            if mid2 == 0:
                left2 = float("-inf")
            else:
                left2 = nums2[mid2-1] 
            if mid2 == len(nums2):
                right2 = float("inf")
            else:
                right2 = nums2[mid2]
            if max(left1, left2)<=min(right1, right2):
                left_max = max(left1, left2)
                right_min = min(right1, right2)
                if (len(nums1)+len(nums2))%2 != 0:
                    return left_max
                else:
                    return (left_max+right_min)/2
            elif left1>right2:
                high = mid1-1
            else:
                low = mid1+1