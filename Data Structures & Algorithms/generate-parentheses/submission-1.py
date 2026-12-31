class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        bracket=[]
        result=[]
        self.solve(0,0,bracket,result,n)
        return result
    def solve(self,i,total,bracket,result,n):
        if i==2*n:
            if total==0:
                result.append("".join(bracket.copy()))
            return
        if total<n:
            bracket.append('(')
            self.solve(i+1,total+1,bracket,result,n)
            bracket.pop()
        if total>0:
            bracket.append(')')
            self.solve(i+1,total-1,bracket,result,n)
            bracket.pop()

        