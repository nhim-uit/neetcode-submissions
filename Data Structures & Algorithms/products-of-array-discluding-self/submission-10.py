class Solution:
    def productExceptSelf1(self, nums: list[int]) -> list[int]:
        res = []
        pre_ls = []
        pos_ls = []
        pre = pos = 1

        for i in range(len(nums)):
            pre *= nums[i]
            pre_ls.append(pre)
            pos *= nums[len(nums)- 1 - i]
            pos_ls.insert(0, pos)

        for i in range(len(nums)):
            if i == 0:
                res.append(1*pos_ls[i+1])
            elif i == len(nums) - 1:
                res.append(1*pre_ls[i-1])
            else:
                res.append(pre_ls[i-1] * pos_ls[i+1])  
        return res

    def productExceptSelf(self, nums: list[int]) -> list[int]:
        res = [1] * len(nums)

        pre = 1
        for i in range(len(nums)):
            res[i] = pre
            pre *= nums[i]

        pos = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= pos
            pos *= nums[i]

        return res