class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        min_length = min(len(s) for s in strs)

        for index in range(min_length):
            char = strs[0][index]

            for word in strs:
                if char != word[index]:
                    return strs[0][:index]
        
        return strs[0][:min_length]