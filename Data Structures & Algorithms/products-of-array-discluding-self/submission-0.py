class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        temp = 1
        res = []

        if nums.count(0) >= 2:
            temp = 0

        flag_zero = False

        for i in nums:
            if i != 0:
                temp *= i
            else:
                flag_zero = True

        for i in nums:
            if flag_zero:
                if i == 0:
                    res.append(temp)
                else:
                    res.append(0)
            else:
                res.append(temp//i)
        return(res)