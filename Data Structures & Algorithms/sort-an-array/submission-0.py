class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) <= 1:
            return nums
        
        mid = len(nums) // 2
        left_half = self.sortArray(nums[:mid])
        right_half = self.sortArray(nums[mid:])
        
        i = j = 0
        merged = []
        
        while i < len(left_half) and j < len(right_half):
            if left_half[i] <= right_half[j]:
                merged.append(left_half[i])
                i += 1
            else:
                merged.append(right_half[j])
                j += 1

        # Append any remaining elements from the left half
        while i < len(left_half):
            merged.append(left_half[i])
            i += 1

        # Append any remaining elements from the right half
        while j < len(right_half):
            merged.append(right_half[j])
            j += 1

        return merged