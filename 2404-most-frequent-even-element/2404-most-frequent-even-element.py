class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        d={}
        l=[]
        for i in nums:
            if i %2==0:
                d[i]=d.get(i,0)+1
            ma=max(d.values(),default=-1)
        for i in d:
            if d[i]==ma:
                l.append(int(i))
        return min(l,default=-1)

      
        