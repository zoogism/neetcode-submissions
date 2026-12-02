class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:


        prefix = [1] * len(nums)

        running_sum = 1

        for i in range(len(prefix)):
            prefix[i] = running_sum
            running_sum *= nums[i]

        
        suffix = [1] * len(nums)
        running_sum = 1


        for i in range(len(suffix)-1,-1,-1):
            suffix[i] = running_sum
            running_sum *= nums[i]

        res = [0] * len(prefix)

        for i in range(len(res)):
            res[i] = prefix[i] * suffix[i]
        
        return res
        