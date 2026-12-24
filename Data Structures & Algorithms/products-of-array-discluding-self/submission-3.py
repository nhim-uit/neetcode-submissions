class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        temp = 1
        res = []

        if nums.count(0) >= 2:
            return [0 for i in range(len(nums))]

        prod = 1
        for i in nums:
            prod *= i
        

        for i in range(len(nums)):
            temp = 1

            if nums[i] == 1:
                temp = prod
                res.append(temp)
                continue
            
            if nums[i] == -1:
                temp = prod * -1
                res.append(temp)
                continue

            for j in (nums[0:i] + nums[i+1:len(nums)]):
                if j == 1:
                    continue
                temp *=j
            res.append(temp)
        return res