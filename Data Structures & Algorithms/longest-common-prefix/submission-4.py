class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        strs.sort(key=len)
        lcp = []

        for index in range(len(strs[0])):
            char = strs[0][index]
            
            for word in strs:
                if char != word[index]:
                    return "".join(lcp)
            
            lcp.append(char)
        
        return strs[0]