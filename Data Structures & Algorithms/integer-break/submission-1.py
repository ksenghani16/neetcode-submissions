class Solution:
    def integerBreak(self, n: int) -> int:
        dp=[0]*(n+1)
        dp[0]=0
        dp[1]=1
        for i in range(2,n+1):
            for j in range(1,i):
                dp[i]=max(dp[i],j*max(i-j,dp[i-j]))
        return dp[n]
        # Try splitting i into j and (i-j).
# Either keep the remaining part as it is (i-j)
# or break it further using dp[i-j].
# Multiply both parts and take the maximum product.
