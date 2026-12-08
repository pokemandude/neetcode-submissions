class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums2 = []
        for num in nums:
            nums2.append(target-num)
        for i in range(len(nums2)-1):
            for j in range(i+1,len(nums)):
                if nums2[i] == nums[j]:
                    return [i,j]