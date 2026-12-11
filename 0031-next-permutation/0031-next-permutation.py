class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        i = len(nums) - 2
        
        # Step 1: find first decreasing element from right
        while i >= 0 and nums[i] >= nums[i+1]:
            i -= 1
        
        # Step 2: find just larger element
        if i >= 0:
            j = len(nums) - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
        
        # Step 3: reverse the remaining part
        left = i + 1
        right = len(nums) - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1