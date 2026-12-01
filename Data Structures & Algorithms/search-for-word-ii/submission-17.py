class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False
        self.count = 0


class Solution:
    def __init__(self):
        self.root = TrieNode()


    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        rows, cols = len(board), len(board[0])
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]

        for word in words:
            self.addWord(word)

        res = []

        def dfs(r: int, c: int, node: TrieNode, visited: set[tuple[int]], word: str) -> None:
            if r >= rows or r < 0 or c >= cols or c < 0:
                return
            if (r, c) in visited:
                return
            if board[r][c] not in node.children or node.children[board[r][c]].count <= 0:
                return

            visited.add((r, c))
            word += board[r][c]

            if node.children[board[r][c]].isEnd:
                res.append(word)
                self.removeWord(word)

            for direction in directions:
                nextr = r + direction[0]
                nextc = c + direction[1]
                dfs(nextr, nextc, node.children[board[r][c]], visited, word)
                
            visited.remove((r, c))
            word = word[:-1]


        for r in range(rows):
            for c in range(cols):
                dfs(r, c, self.root, set(), "")

        return res


    def addWord(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
            node.count += 1
        node.isEnd = True


    def removeWord(self, word: str) -> None:
        node = self.root
        for c in word:
            node = node.children[c]
            node.count -= 1
        node.isEnd = False
        