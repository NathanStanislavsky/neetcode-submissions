class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for word in strs:
            str_freq = [0] * 26

            for letter in word:
                str_freq[ord(letter) - ord('a')] += 1

            res[tuple(str_freq)].append(word)

        return list(res.values())