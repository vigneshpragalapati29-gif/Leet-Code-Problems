class Solution(object):
    def restoreIpAddresses(self, s):
        """
        :type s: str
        :rtype: List[str]
        """
        def backtrack(start, path):
            if len(path) == 4:
                if start == len(s):
                    result.append(".".join(path))
                return
            
            for i in range(start, min(start + 3, len(s))):
                num_str = s[start:i+1]
                if num_str[0] == '0' and len(num_str) > 1:
                    continue
                if int(num_str) > 255:
                    break
                
                path.append(num_str)
                backtrack(i + 1, path)
                path.pop()
        
        result = []
        backtrack(0, [])
        return result