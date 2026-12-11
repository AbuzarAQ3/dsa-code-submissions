class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # pythonic approach
        '''
        return sorted(t) == sorted(s)
        '''
        
        # optimised hashmap approach T O(n) and S O(n)
        if len(s) != len(t):
            return False
        
        s_elements = dict()
        for char in s:
            if char not in s_elements:
                s_elements[char] = 1
            else:
                s_elements[char] += 1

        t_elements = dict()
        for char in t:
            if char not in t_elements:
                t_elements[char] = 1
            else:
                t_elements[char] += 1

        if t_elements != s_elements:
            return False

        return True