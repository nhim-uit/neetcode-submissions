class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = {}

        # use bucket sort
        bucket = [[] for _ in range(len(nums))]

        for i in nums:
            res[i] = res.get(i, 0) + 1

        for key, v in res.items():
            bucket[v-1].append(key)

        d = []

        # print(f"bucket = {bucket}")

        for i in range(len(bucket) - 1, -1, -1):
            if len(d) < k:
                for j in bucket[i]:
                    d.append(j)
               
        # print(f"d = {d}")
        return d
        

