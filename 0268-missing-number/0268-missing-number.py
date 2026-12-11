class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        

        # Sum of 0..n minus sum of nums
        return (len(nums) * (len(nums) + 1) // 2) - sum(nums)