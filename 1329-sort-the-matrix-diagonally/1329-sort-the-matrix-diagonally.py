class Solution:
    def diagonalSort(self, mat: list[list[int]]) -> list[list[int]]:
        d={}
        a=mat
        for i in range(0,len(a)):
            for j in range(0,len(a[0])):
                d.setdefault(i-j,[]).append(a[i][j])
        for i in d:

            d[i].sort()
        for i in range(0,len(a)):
            for j in range(0,len(a[0])):
                a[i][j]=d[i-j].pop(0)
        return a


        