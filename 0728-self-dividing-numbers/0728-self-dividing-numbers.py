class Solution(object):
    def selfDividingNumbers(self, left, right):
        li=[]
        
        def selfd(i):
            t=i
            while t>0:
                x=t%10
                if x==0:
                    return False
                if i%x !=0:
                    return False
                t=t//10
            return True
        for i in range(left,right+1):
            if selfd(i):
                li.append(i)
        return li