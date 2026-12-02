class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        toPacific, toAtlantic = set(), set()

        def dfs(prevHeight: int, r: int, c: int, visited: set[tuple[int]]) -> None:
            if r >= rows or r < 0 or c >= cols or c < 0:
                return
            if (r, c) in visited:
                return
            if prevHeight > heights[r][c]:
                return
            
            visited.add((r, c))
            for direction in directions:
                dfs(
                    heights[r][c], 
                    r + direction[0], 
                    c + direction[1], 
                    visited
                )


        for r in range(rows):
            dfs(0, r, 0, toPacific)
            dfs(0, r, cols - 1, toAtlantic)

        for c in range(cols):
            dfs(0, 0, c, toPacific)
            dfs(0, rows - 1, c, toAtlantic)

        res = []
        for r in range(rows):
            for c in range(cols):
                if (r, c) in toPacific and (r, c) in toAtlantic:
                    res.append([r, c])
        return res