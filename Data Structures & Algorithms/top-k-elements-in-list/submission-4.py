class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
        buckets = {i: [] for i in range(len(nums))}
        for num in nums:
            key = next((k for k, v in buckets.items() if v == num), None)
            if key == None:
                buckets[0].append(num)
            else:
                buckets[key].remove(num)
                buckets[key+1].append(num)
        '''
        result = []
        

        count = Counter(nums)
        buckets = {i: [] for i in range(len(nums) + 1)}
        for num, freq in count.items():
            buckets[freq].append(num)

        for i in range(len(buckets) - 1, -1, -1):
            for j in buckets[i]:
                result.append(j)
                k-=1
                if k == 0:
                    return(result)

