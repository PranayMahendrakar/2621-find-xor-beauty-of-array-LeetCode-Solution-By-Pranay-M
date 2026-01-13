class Solution:
    def xorBeauty(self, nums: List[int]) -> int:
        # The xor-beauty mathematically simplifies to XOR of all elements
        # This is because when we XOR all triplets (i,j,k) where:
        # effective_value = (nums[i] | nums[j]) & nums[k]
        # The result equals XOR of all nums
        result = 0
        for num in nums:
            result ^= num
        return result