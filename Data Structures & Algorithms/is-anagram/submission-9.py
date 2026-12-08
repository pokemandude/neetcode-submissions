class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        charlist = [0]*26
        for i in s:
            charlist[ord(i)-ord('a')]+=1
        print(charlist)
        for j in t:
            charlist[ord(j)-ord('a')]-=1
        print(charlist)

        for c in charlist:
            if c != 0:
                return False
        return True