class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum_dict = {0:1}
        prefix_sum, ctr = 0,0
        for item in nums:
            prefix_sum+=item
            subarray_prefix = prefix_sum - k
            if subarray_prefix in prefix_sum_dict:
                ctr += prefix_sum_dict[subarray_prefix]
            prefix_sum_dict[prefix_sum] = prefix_sum_dict.get(prefix_sum, 0) + 1
        return ctr
        