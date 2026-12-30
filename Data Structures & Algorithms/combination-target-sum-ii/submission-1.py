class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        result=[]
        start=0
        self.solve(0,0,[],candidates,target,result,0)
        return result
    def solve(self,i,total,subset,candidates,target,result,start):
        if total==target:
            result.append(subset.copy())
        if total>target:
            return
        if i>=len(candidates):
            return
        
        for i in range(start,len(candidates)):
            if i>start and candidates[i]==candidates[i-1]:
                continue
            Sum=total+candidates[i]
            subset.append(candidates[i])
            self.solve(i+1,Sum,subset,candidates,target,result,i+1)
            Sum=total
            subset.pop()
          
        



        