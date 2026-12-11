class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        # Copy the last row as our initial DP state
        dp = triangle[-1][:]
        
        # Iterate from second-last row up to the top
        for i in range(len(triangle) - 2, -1, -1):
            for j in range(len(triangle[i])):
                dp[j] = triangle[i][j] + min(dp[j], dp[j + 1])
        
        return dp[0]