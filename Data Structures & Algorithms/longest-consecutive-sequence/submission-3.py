class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        d = set()

        for i in nums:
            d.add(i)
        
        c = 0
        max_c = 0
        d = sorted(list(d))
        print(d)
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



        

        