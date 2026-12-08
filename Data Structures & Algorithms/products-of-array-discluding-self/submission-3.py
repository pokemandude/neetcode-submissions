class Solution:
    import math
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        product = math.prod(nums)
        for i in range(len(nums)):
            if nums[i] == 0:
                output.append(math.prod(nums[:i]+nums[i+1:]))
            else:
                output.append(int(product/nums[i]))
        return output
