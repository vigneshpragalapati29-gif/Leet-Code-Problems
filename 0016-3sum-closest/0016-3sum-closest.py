class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        res=[]
        nums.sort()
        for i in range(len(nums)-2):
            l=i+1
            r=len(nums)-1
            while l<r:
                tot=nums[i]+nums[l]+nums[r]
                res.append(tot)
                if tot<target:
                    l+=1
                else:
                    r-=1
        return min(res,key=lambda x:abs(x-target))        