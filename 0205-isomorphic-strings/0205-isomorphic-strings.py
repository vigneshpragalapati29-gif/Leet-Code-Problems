class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        d = {}
        f = {}

        for i in range(len(s)):
            a = s[i]
            b = t[i]

            if a in d:
                if d[a] != b:
                    return False
            else:
                d[a] = b

            if b in f:
                if f[b] != a:
                    return False
            else:
                f[b] = a

        return True
