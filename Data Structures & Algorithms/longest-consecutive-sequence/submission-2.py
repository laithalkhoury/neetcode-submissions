class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
    
        if len(nums) == 0:
            return 0
        
        set_nums = set(nums)

        longest = 0

        for n in nums:
            if n - 1 not in set_nums:
                current = n
                length = 1
                while current + 1 in set_nums:
                    current += 1
                    length += 1
                longest = max(length, longest)
                
        return longest