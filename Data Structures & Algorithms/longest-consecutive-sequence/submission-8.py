class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        seen = set(nums)
    

        max_c = 0

        for i in seen:
            # check if it's the start of a sequence
            if (i - 1) not in seen:
                c = 0
                while (i + c) in seen:
                    c += 1
                max_c = max(c, max_c)
        return max_c


    def longestConsecutive1(self, nums: List[int]) -> int:
        if not nums:
            return 0

        d = set()

        for i in nums:
            d.add(i)
        
        c = 0
        max_c = 0
        d = sorted(list(d)) # O(nlogn)
 
        min_value = d[0]

        for i in range(1, len(d)):
            if abs(d[i] - min_value) == 1:
                c += 1
                if max_c < c:
                    max_c = c
                min_value = d[i]
                continue
            else:
                min_value = d[i]
                if max_c < c:
                    max_c = c
                c = 0
        
        return max_c + 1



        

        