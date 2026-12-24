class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen = {}
        seen1 = {}

        for i in s:
            seen[i] = seen.get(i, 0) + 1
        
        for i in t:
            seen1[i] = seen1.get(i, 0) + 1
        
        return seen == seen1
        