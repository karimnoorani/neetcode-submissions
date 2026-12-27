class Solution:
    def groupAnagrams(self, words: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for word in words:
            sorted_word = "".join(sorted(word))
            groups[sorted_word].append(word)
        
        return list(groups.values())