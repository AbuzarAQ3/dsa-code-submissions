class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:


        # bruteforce approach T O(n*n) S O(1)
        '''
        n = len(nums)
        for i in range(n):
            for j in range(i+1, n):
                if nums[i] == nums[j]:
                    return True
        return False
        '''    

        # pythonic approach T O(n) S O(1)
        '''
        return len(nums) != len(set(nums))
        '''
        
        # optimized approach, hashmap T O(n) S O(n)
        
        set_of_elements = set()
        for num in nums:
            if num in set_of_elements:
                return True
            set_of_elements.add(num)
        return False
        
