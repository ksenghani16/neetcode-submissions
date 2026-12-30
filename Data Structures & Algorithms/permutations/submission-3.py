class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result=[]
        used=[False]*len(nums)
        self.solve(0,[],result,nums,used)
        return result
    def solve(self,i,subset,result,nums,used):
        if len(subset)==len(nums):
            result.append(subset.copy())
            return result
        for i in range(len(nums)):
            if used[i]:
                continue
            subset.append(nums[i])
            used[i]=True
            self.solve(i,subset,result,nums,used)
            subset.pop()
            used[i]=False
        

        