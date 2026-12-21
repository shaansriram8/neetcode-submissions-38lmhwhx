class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longest = 0
        ctr = 1
        for num in nums:
            if num-1 not in seen: #valid starting point
                curr = num
                ctr = 1
                while curr+1 in seen:
                    curr +=1
                    ctr +=1
            longest = max(longest, ctr)
        return longest
        
                
