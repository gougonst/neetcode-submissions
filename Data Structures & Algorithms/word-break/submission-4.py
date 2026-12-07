class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False


class Trie:
    def __init__(self):
        self.root = TrieNode()


    def addWord(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.isEnd = True


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        trie = Trie()

        for word in wordDict:
            trie.addWord(word)

        # dp: Can ith-ended string separated.
        dp = [False] * n

        def traverseTrie(i: int):
            node = trie.root
            while i < n and s[i] in node.children:
                if node.children[s[i]].isEnd:
                    dp[i] = True
                node = node.children[s[i]]
                i += 1

        
        for i in range(n):
            if i == 0 or dp[i - 1]:
                traverseTrie(i)
            if dp[n - 1]:
                return True
        return False





