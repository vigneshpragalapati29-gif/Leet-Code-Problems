class Solution:
    def longestPalindrome(self, s: str) -> int:
        d={}
        res=0
        m=0
        x=True
        for i in s:
            d[i]=d.get(i,0)+1
        for x in d.values():
            if x%2==0:
                res+=x
            else:
                res+=x-1
        if res<len(s):
            res+=1
        return res

        
        