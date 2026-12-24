class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        temp = []
        temp1 = []
        temp2 = {}
        for i in strs:
            c = sorted(i)
            c = "".join(c)
            temp2[c] = temp2.get(c, []) + [i]


        return (list(temp2.values()))