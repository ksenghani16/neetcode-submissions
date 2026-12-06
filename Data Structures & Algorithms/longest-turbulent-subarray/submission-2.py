class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        up=0
        down=0
        ans=0
        for i in range(len(arr)):
            if arr[i]>arr[i-1]:
                up=down+1
                down=1
            elif arr[i]<arr[i-1]:
                down=up+1
                up=1  
            else:
                up=1
                down=1
            ans=max(up,down,ans)
        return ans

        