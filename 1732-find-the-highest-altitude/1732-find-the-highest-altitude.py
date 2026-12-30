class Solution:
    def largestAltitude(self, gain: list[int]) -> int:

        ma=0
        cur=0
        for i in range(len(gain)):
            cur=cur+gain[i]
            ma=max(ma,cur)
        return ma
    
            
