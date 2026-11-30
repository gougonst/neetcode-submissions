class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = defaultdict(list)
        for edge in edges:
            graph[edge[0]].append(edge[1])
            graph[edge[1]].append(edge[0])

        visited = set()

        def dfs(node: int) -> None:
            if node in visited:
                return

            visited.add(node)
            for child in graph[node]:
                dfs(child) 

        counter = 0
        for i in range(n):
            if i in visited:
                continue
            dfs(i)
            counter += 1

        return counter