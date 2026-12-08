class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs)>0:
            encodedStr = strs[0]
            encodedStr = ""
            for i in range(len(strs)):
                encodedStr+="ñ"
                encodedStr+=strs[i]
            return encodedStr
        else:
            return ""

    def decode(self, s: str) -> List[str]:
        if s == "":
            return []
        else:
            result=s.split('ñ')
            result.pop(0)
            return result
