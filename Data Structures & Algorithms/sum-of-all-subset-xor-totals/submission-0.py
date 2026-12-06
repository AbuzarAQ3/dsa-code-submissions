class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:

        total_sum = 0
        n = len(nums)

        for subset_mask in range(1 << n):
            xor_value = 0
          
            for bit_position in range(n):

                if (subset_mask >> bit_position) & 1:
                    xor_value ^= nums[bit_position]

            total_sum += xor_value
      
        return total_sum