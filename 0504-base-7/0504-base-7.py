class Solution:
    def convertToBase7(self, num: int) -> str:
        res=""
        n=num
        num=abs(num)
        if num==0:
            return '0'
        while num>0:
            res+=str(num%7)
            num=num//7
        x=res[::-1]
        if n<0:
            x='-'+x
        return x
