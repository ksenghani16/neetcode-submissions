class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        rows=len(matrix)
        columns=len(matrix[0])
        ans=0
        dp=[[0]*columns for _ in range(rows)]
        for i in range(rows):
            for j in range(columns):
                ans=max(ans,self.dfs(i,j,dp,matrix))
        return ans
    def dfs(self,i,j,dp,matrix):
        rows=len(matrix)
        columns=len(matrix[0])
        if dp[i][j]!=0:
            return dp[i][j]
        dp[i][j]=1
        for xx,yy in [(0,1),(1,0),(0,-1),(-1,0)]:
            new_x=i+xx
            new_y=j+yy
            if new_x<0 or new_y<0 or new_x>=rows or new_y>=columns:
                continue
            if matrix[new_x][new_y]<=matrix[i][j]:
                continue
            dp[i][j]=max(dp[i][j],1+self.dfs(new_x,new_y,dp,matrix))
        return dp[i][j]

                
