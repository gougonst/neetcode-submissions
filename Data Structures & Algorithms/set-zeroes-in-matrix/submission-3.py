class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows, cols = len(matrix), len(matrix[0])

        isFirstRowZero = False
        isFirstColZero = False

        for i in range(cols):
            if matrix[0][i] == 0:
                isFirstRowZero = True

        for i in range(rows):
            if matrix[i][0] == 0:
                isFirstColZero = True

        for r in range(1, rows):
            for c in range(1, cols):
                if matrix[r][c] == 0:
                    matrix[r][0] = 0
                    matrix[0][c] = 0

        for i in range(1, cols):
            if matrix[0][i] == 0:
                for r in range(1, rows):
                    matrix[r][i] = 0

        for i in range(1, rows):
            if matrix[i][0] == 0:
                for c in range(1, cols):
                    matrix[i][c] = 0

        if isFirstRowZero:
            for i in range(cols):
                matrix[0][i] = 0

        if isFirstColZero:
            for i in range(rows):
                matrix[i][0] = 0
        