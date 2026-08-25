class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        num_set = set(nums) #{it will arrange the list in oders !!}
        longest = 0

        for num in num_set:#{iterate}    
            if (num-1) not in num_set:

                length = 1

                while (num + length) in num_set:
                    length += 1

                longest = max(longest,length)

        return longest 