class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)

        # i: layer
        for i in range(n - 1):
            # j: each cell
            for j in range(i, n - 1 - i):
                prev = matrix[i][j]
                matrix[j][n - 1 - i], prev = prev, matrix[j][n - 1 - i]
                matrix[n - 1 - i][n - 1 - j], prev = prev, matrix[n - 1 - i][n - 1 - j]
                matrix[n - 1 - j][i], prev = prev, matrix[n - 1 - j][i]
                matrix[i][j], prev = prev, matrix[i][j]
