class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        
        for i in range(len(nums)-1,0,-1):
            s=0
            for j in range(i,-1,-1):
                s+=nums[j]
            nums[i]=s
        return nums

         
        