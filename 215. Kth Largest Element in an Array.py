class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        sorted_nums=sorted(nums)                               # First the array is sorted using inbuild function
        return sorted_nums[-k]                                 # I find and return the Kth largest element in array by reverse indexing technique

#Time complexity : O(n log n) - 	Sorting
#Space complexity : O(n) - New sorted list
