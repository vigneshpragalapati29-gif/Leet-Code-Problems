class Solution(object):
    def countDigits(self, num):
        count=0
        temp=num
        while num>0:
            x=num%10
            if temp%x==0:
                count=count+1
            num=num//10
        return count

       

        