class Solution:
    def scoreOfString(self, s: str) -> int:
        n=len(s)
        sum=0
        for i in range(n-1):
            d=abs(ord(s[i])-ord(s[i+1]))
            sum=sum+d
        return sum