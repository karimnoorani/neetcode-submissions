class Solution:
    def groupAnagrams(self, words: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        
        for word in words:
            count = [0] * 26

            for char in word:
                count[ord(char)-ord('a')] += 1
            
            groups[tuple(count)].append(word)
        
        return list(groups.values())