class TrieNode:
    def __init__(self):
        self.children = {}
        self.count = 0

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
            curr.count += 1

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        trie = Trie()
        
        for word in strs:
            trie.insert(word)
        
        curr = trie.root
        longest_common_prefix = []
        while (len(curr.children) == 1 and 
              curr.children[next(iter(curr.children))].count == len(strs)):
            child = next(iter(curr.children))
            longest_common_prefix.append(child)
            curr = curr.children[child]
        
        return "".join(longest_common_prefix)