class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''anagramlist = []
        asciilist = [None]*len(strs)
        for i in range(len(strs)):
            asciilist[i]=set(strs[i].encode('ascii'))
        '''

        grouped = defaultdict(list)
        for word in strs:
            key = [0]*26
            for i in range(len(word)):
                key[ord(word[i])-97]+=1
            #grouped[','.join(map(str,key))].append(word)
            grouped[tuple(key)].append(word)
        result = list(grouped.values())
        return result