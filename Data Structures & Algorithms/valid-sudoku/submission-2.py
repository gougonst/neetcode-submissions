class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def checkValidness(visited: List[bool], r: int, c: int) -> bool:
            if board[r][c] == '.':
                return True
            if visited[int(board[r][c]) - 1]:
                return False
            visited[int(board[r][c]) - 1] = True
            return True


        # Check rows
        for r in range(9):
            visited = [False] * 9
            for c in range(9):
                if not checkValidness(visited, r, c):
                    return False

        # Check cols
        for c in range(9):
            visited = [False] * 9
            for r in range(9):
                if not checkValidness(visited, r, c):
                    return False

        # Check sub-boxes
        for grid in range(9):
            visited = [False] * 9
            for cell in range(9):
                r = (grid // 3) * 3 + (cell // 3)
                c = (grid % 3) * 3 + (cell % 3)
                if not checkValidness(visited, r, c):
                    return False

        return True
