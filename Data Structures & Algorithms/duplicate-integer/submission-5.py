class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        set = {}
        for i in nums:
            if i in set:
                set[i]+=1
            else:
                set[i] =1
            if set[i]>1:
                return True
        return False       