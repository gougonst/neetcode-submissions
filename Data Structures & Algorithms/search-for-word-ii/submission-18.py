class TrieNode:
    def __init__(self):
        self.children = {}
        self.count = 0
        self.isEnd = False


class Solution:
    def __init__(self):
        self.root = TrieNode()


    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        rows, cols = len(board), len(board[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for word in words:
            self.addWord(word)

        res = []

        def searchTrie(node: TrieNode, r: int, c: int, word: str, visited: set[tuple[int]]) -> None:
            if r >= rows or r < 0 or c >= cols or c < 0:
                return
            if (r, c) in visited:
                return
            if board[r][c] not in node.children:
                return
            if node.children[board[r][c]].count <= 0:
                return
            
            visited.add((r, c))
            word += board[r][c]

            if node.children[board[r][c]].isEnd:
                res.append(word)
                self.removeWord(word)

            for direction in directions:
                searchTrie(
                    node.children[board[r][c]], 
                    r + direction[0], 
                    c + direction[1], 
                    word, 
                    visited
                )
            word = word[:-1]
            visited.remove((r, c))


        for r in range(rows):
            for c in range(cols):
                searchTrie(self.root, r, c, "", set())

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