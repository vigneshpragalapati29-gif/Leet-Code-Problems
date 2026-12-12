class Solution:
    def isPalindrome(self, s: str) -> bool:
        res=""
        for i in s:
            if i.isalpha() or i.isdigit():
                res=res+i
        res=res.lower()
        return res==res[::-1]
        