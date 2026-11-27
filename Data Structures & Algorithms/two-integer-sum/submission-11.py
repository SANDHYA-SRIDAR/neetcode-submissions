class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = []
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in nums[i+1:]:
                seen.append(i)
                seen.append(nums.index(complement, i+1))
                return seen
        return []