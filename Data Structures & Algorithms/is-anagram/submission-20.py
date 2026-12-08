class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        arrs = [0]*26
        arrt = [0]*26
        alph = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
        for i in s:
            arrs[alph.index(i)]+=1
        for j in t:
            arrt[alph.index(j)]+=1
        if arrs == arrt:
            return True
        else:
            return False


        '''
        if len(s)!=len(t):
            return False
        for l in s:
            if l in t:
                t=t.replace(l, "", 1)
                if len(t)==0:
                    return True
        return False
        '''