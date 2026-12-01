class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False


class Solution:
    def __init__(self):
        self.root = TrieNode()


    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        rows, cols = len(board), len(board[0])
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]

        for word in words:
            self.addWord(word)

        res = set()


        def dfs(r: int, c: int, node: TrieNode, visited: set[tuple[int]], word: str) -> None:
            if node.isEnd:
                res.add(word)
            if r >= rows or r < 0 or c >= cols or c < 0:
                return
            if (r, c) in visited:
                return
            if board[r][c] not in node.children:
                return

            visited.add((r, c))
            word += board[r][c]
            for direction in directions:
                nextr = r + direction[0]
                nextc = c + direction[1]
                dfs(nextr, nextc, node.children[board[r][c]], visited, word)
            visited.remove((r, c))
            word = word[:-1]



        for r in range(rows):
            for c in range(cols):
                dfs(r, c, self.root, set(), "")

        return list(res)


    def addWord(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.isEnd = True
        