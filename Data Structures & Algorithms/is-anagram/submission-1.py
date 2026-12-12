class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        n=len(s)
        m=len(t)
        if m!=n:
            return False
        countS,countT={},{}
        for i in range(m):
            countS[s[i]]=1+countS.get(s[i],0)
            countT[t[i]]=1+countT.get(t[i],0)

        for j in countT:
            if countT[j]!=countS.get(j,0):
                return False
        return True
                