class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        colVisited, rowVisited, gridVisited = defaultdict(set), defaultdict(set), defaultdict(set)

        rows, cols = len(board), len(board[0])
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == '.':
                    continue

                gridIdx = (r // 3) * 3 + c // 3
                val = board[r][c]
                if val in colVisited[c]:
                    return False
                if val in rowVisited[r]:
                    return False
                if val in gridVisited[gridIdx]:
                    return False
                colVisited[c].add(val)
                rowVisited[r].add(val)
                gridVisited[gridIdx].add(val)
        return True