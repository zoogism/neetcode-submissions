class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        res = []
        nums.sort()

        
        for i, a in enumerate(nums):
            if a > 0:
                break # if anchor is already bigger and list is sorted then the L and R aee naturallt bigger then 0 so we can neber have zero hence check needed 
            
            if i > 0 and nums[i] == nums[i-1]:
                continue
        # if i > 0 check is there for nxr line nums[i-1] so ir does nor big out this line only runs when i is past 0 
        # a == nums[i-1] is making sure we dont end up repeating the code so we skip lines below via continue if current a == previous 

            l = i + 1
            r = len(nums) - 1

            while l < r:
                
                sum = a + nums[l] + nums[r]

                if sum > 0:
                    r -= 1
                elif sum < 0:
                    l += 1
                else:
                    res.append([a,nums[l], nums[r]])
                    l += 1
                    r -= 1

                    while nums[l] == nums[l-1] and l < r:
                        l += 1
            
        return res
    
            



        

        