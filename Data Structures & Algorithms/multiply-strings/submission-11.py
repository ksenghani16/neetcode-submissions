class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        m=len(num1)
        n=len(num2)
        result=[0]*(n+m)
        answer=""
        if num1=="0" or num2=="0":
            return "0"
        for i in range(m-1,-1,-1):
            for j in range(n-1,-1,-1):
                digit1=(ord(num1[i])-ord('0'))
                digit2=(ord(num2[j])-ord('0'))
                product=digit1*digit2
                p=i+j
                q=i+j+1
                total=product+result[q]
                result[q]=total%10
                result[p]+=total//10
        start=0
        if start<len(result) and result[start]==0:
                start+=1 
                
        for x in result[start:]:
            answer+=str(x)
        return answer 
                