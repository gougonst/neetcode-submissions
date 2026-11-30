class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = defaultdict(set)
        for edge in edges:
            graph[edge[0]].add(edge[1])
            graph[edge[1]].add(edge[0])

        visited = set()

        def dfs(node: int) -> bool:
            if node in visited:
                return False

            visited.add(node)
            for child in graph[node]:
                graph[child].remove(node)
                if not dfs(child):
                    return False
            return True





        if not dfs(0):
            return False

        return len(visited) == n