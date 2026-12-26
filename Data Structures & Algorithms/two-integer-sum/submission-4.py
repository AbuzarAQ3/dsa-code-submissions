class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # bruteforce T O(n*2) S O(1)
        '''
        n = len(nums)
        for i in range(n):
            for j in range(i, n):
                if nums[i] + nums[j] == target:
                    return [i,j]
        return False
        '''

        # optimized hashmap T O(n) S O(n)
        '''
        n = len(nums)
        nums_dict = dict()
        for i, num in enumerate(nums):
            nums_dict[num] = i
        for i, num in enumerate(nums):
            difference = target - num
            if difference in nums_dict and nums_dict[difference] != i:
                return [i, nums_dict[difference]]
        return []
        '''

        # optimized hashmap(pythonic) T O(n) S O(n)
        nums_dict = {}
        for i, element in enumerate(nums):
            difference = target - element
            if difference in nums_dict:
                return [nums_dict[difference], i]
            nums_dict[element] = i
