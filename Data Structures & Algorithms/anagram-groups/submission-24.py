class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped = defaultdict(list)
        for word in strs:
            key = [0]*26
            for i in range(len(word)):
                key[ord(word[i])-97]+=1
            grouped[tuple(key)].append(word)
        result = list(grouped.values())
        return result