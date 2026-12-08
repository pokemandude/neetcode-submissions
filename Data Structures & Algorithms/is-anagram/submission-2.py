class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        slist = []
        tlist = []
        for i in range(len(s)):
            slist.append(s[i])
            tlist.append(t[i])
        
        for c in slist:
            if c in tlist:
                tlist.remove(c)
        
        if len(tlist) == 0:
            return True
        else:
            return False

        

        