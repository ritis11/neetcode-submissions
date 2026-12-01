class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        cntr = {}
        length = len(nums)//2
        for item in nums:
            cntr[item] = cntr.get(item, 0) + 1
        for key, value in cntr.items():
            if value > length:
                return key
            
        