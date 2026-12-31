class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        n=len(nums)
        lsum=[0]*n
        rsum=[0]*n
        ans=[]
        for i in range(1,len(nums)):
            lsum[i]=nums[i-1]+lsum[i-1]
        for i in range(len(nums)-2,-1,-1):
            rsum[i]=nums[i+1]+rsum[i+1]
        for i in range(n):
            ans.append(abs(lsum[i]-rsum[i]))
        return ans
            
        
        