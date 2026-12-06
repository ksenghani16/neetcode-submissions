class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        n=len(s)
        dp=[False]*(n+1)
        dp[0]=True
        for i in range(1,n):
            if s[i]=='0':
                for j in range(max(0,i-maxJump),(i-minJump)+1):
                    if dp[j]:
                        dp[i]=True
                        break
        return dp[n-1]

        