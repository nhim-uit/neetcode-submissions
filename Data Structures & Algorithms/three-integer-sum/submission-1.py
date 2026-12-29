class Solution:
    def threeSum(self, nums1: List[int]) -> List[List[int]]:
        d = {}
        res = []
        nums = sorted(nums1)
        # print(nums)

        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1
            target = -nums[i]
            # print(target, nums[left], nums[right])

            while left < right:
                if target == nums[left] + nums[right]:
                    res.append([nums[i], nums[left], nums[right]])
                    left += 1

                elif target > nums[left] + nums[right]:
                    left += 1
       
                else:
                    right -= 1

        result = [list(x) for x in set(map(tuple, res))]  
        return result