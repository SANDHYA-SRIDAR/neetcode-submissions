class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        st = {}
        tt = {}
        for i in range(len(s)):
            if s[i] in st:
                st[s[i]]+=1
            else:
                st[s[i]]=1
            if t[i] in tt:
                tt[t[i]]+=1
            else:
                tt[t[i]]=1
        return st == tt