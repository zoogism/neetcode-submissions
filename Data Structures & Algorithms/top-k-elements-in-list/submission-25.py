class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # nums = [1,2,2,2,3,3]

        freq = [[] for i in range(len(nums) + 1)]
        count = {}

        for num in nums:
            count[num] = 1 + count.get(num, 0)

        # 1: 1
        # 2: 3
        # 3: 2

        for num, count in count.items():
            freq[count].append(num)

        # freq = at index 3 we have 2 since it occurs 3 times and index reps freq , index 2 we have 3, at index 1 is 1

        res = []

        for i in range(len(freq)-1, 0, -1):
            for item in freq[i]:
                res.append(item)

                if len(res) == k:
                    return res
        