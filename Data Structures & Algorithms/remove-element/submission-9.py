class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        left = 0
        right = len(nums) - 1
        
        while left <= right:
            if nums[left] == val:
                nums[left] = nums[right]
                right -= 1  # Shrink the valid boundary; don't advance left yet
            else:
                left += 1   # Current element is valid, keep it and move forward
                
        return left
