class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for word in strs:
            res += str(len(word))
            res += "#"
            res += word

        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            length = 0

            while s[i].isdigit():
                length *= 10
                length += int(s[i])
                i += 1
            
            i += 1

            res.append(s[i:i + length])

            i += length
        
        return res
