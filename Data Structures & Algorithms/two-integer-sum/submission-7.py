class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = {}

        for i in range(len(nums)):
            c = target - nums[i]

            if c not in res:
                res[c] = i

        # print(f"res = {res}")
        for i in range(len(nums) -1, 0, -1):
            # print(f"i = {i}, nums[{i}] = {nums[i]}")
            
            if nums[i] in res.keys() and i != res[nums[i]]:
                return [res[nums[i]], i]
                
        return [-1, -1]