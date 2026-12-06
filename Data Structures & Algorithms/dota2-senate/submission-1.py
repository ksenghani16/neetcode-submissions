class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        s=list(senate)
        R,D=deque(),deque()
        for i in range(len(senate)):
            if s[i]=='R':
                R.append(i)
            if s[i]=='D':
                D.append(i)
        while R and D:
            rturn=R.popleft()
            dturn=D.popleft()
            if rturn<dturn:
                R.append(rturn+len(s))
                """"survived person goes to the end ofq"""
            else:
                D.append(dturn+len(s))
        if R:
            return "Radiant"
        else:
            return "Dire"

        
        