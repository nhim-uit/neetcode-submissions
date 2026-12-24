class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for i in strs:
            res += str(len(i)) + "#" + i
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        res = ""
        d = []
        pos = 0
        i = 0
        length = ""

        while pos < len(s):
            while s[pos] != "#":
                length += s[pos]
                pos += 1
            length = int(length)

            for j in range(pos + 1, pos + length + 1):
                res += s[j]
            
            d.append(res)
            pos += length + 1
            res = ""
            length = ""

        return d    
