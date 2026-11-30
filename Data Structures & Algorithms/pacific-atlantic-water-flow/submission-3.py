class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        rows, cols = len(heights), len(heights[0])
        
        toPacific, toAtlantic = set(), set()

        # for r in range(rows):
        #     toPacific.add((r, 0))
        #     toAtlantic.add((r, cols - 1))

        # for c in range(cols):
        #     toPacific.add((0, c))
        #     toAtlantic.add((rows - 1, c))


        def dfs(prevHeight: int, r: int, c: int, visited: set[tuple[int, int]]) -> None:
            if r >= rows or r < 0 or c >= cols or c < 0:
                return
            if (r, c) in visited:
                return
            if prevHeight > heights[r][c]:
                return
            
            visited.add((r, c))
            for direction in directions:
                nextr = r + direction[0]
                nextc = c + direction[1]
                dfs(heights[r][c], nextr, nextc, visited)


        for r in range(rows):
            dfs(heights[r][0], r, 0, toPacific)
            dfs(heights[r][cols - 1], r, cols - 1, toAtlantic)

        for c in range(cols):
            dfs(heights[0][c], 0, c, toPacific)
            dfs(heights[rows - 1][c], rows - 1, c, toAtlantic)

        res = []
        for r in range(rows):
            for c in range(cols):
                if (r, c) in toPacific and (r, c) in toAtlantic:
                    res.append([r, c])
        return res