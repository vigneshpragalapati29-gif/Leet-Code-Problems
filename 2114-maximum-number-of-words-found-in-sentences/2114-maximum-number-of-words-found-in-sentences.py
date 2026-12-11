class Solution:
    def mostWordsFound(self, sentences: List[str]) -> int:
        
        ans=0
        for i in range(len(sentences)):
            count=0
            s=sentences[i]
            for j in s:
                if j==" ":
                    count+=1
            ans=max(ans,count)
        return ans+1

        