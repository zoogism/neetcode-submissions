class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0

        for num in numSet:
            if (num - 1) not in numSet: # is this beginning 
                length = 1
                while (num + length) in numSet: # keep adding 1 to num seeing how big it gets ie how many conecutive values exist ie num , num +1, num +2, num +3 ie sequence
                    length += 1
                longest = max(length, longest) # store biggest length so far here , if in future a biggee sequence comes then replaces it 
        return longest


# [2,20,4,10,3,4,5]



        