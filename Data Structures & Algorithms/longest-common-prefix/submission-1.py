class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs)==0:
            return 0
        base=strs[0]
        result=""
        for i in range(len(base)):
            for word in strs:
                if i==len(word) or word[i]!=base[i]:
                    return result
            result+=base[i]
        return result