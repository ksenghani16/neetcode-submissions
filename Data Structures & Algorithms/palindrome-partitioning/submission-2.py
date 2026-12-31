class Solution:
    def partition(self, s: str) -> list[list[str]]:
        result=[]
        path=[]
        self.solve(0,path,result,s)
        return result
    def solve(self,start,path,result,s):
        if start==len(s):
            result.append(path.copy())
        for end in range(start,len(s)):
            part=s[start:end+1]
            if part==part[::-1]:
                path.append(part)
                self.solve(end+1,path,result,s)
                path.pop()

        