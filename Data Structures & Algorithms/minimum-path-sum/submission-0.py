class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m=len(grid)
        n=len(grid[0])
        dp=[[0]*n for _ in range(m)]
        dp[0][0]=grid[0][0]
        for i in range(m):
            for j in range(n):
                if i==0 and j==0:
                    continue
                if i>0:
                    up=dp[i-1][j]
                else:
                    up=float('inf')
                if j==0:
                    left=float('inf')
                else:
                    left=dp[i][j-1]
                dp[i][j]=grid[i][j] + min(left,up)
        return dp[m-1][n-1]

        