class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        chars = set()
        for word in words:
            chars |= set(word)

        graph = {c: [] for c in chars}
        indegrees = {c: 0 for c in chars}

        def dfs(l: int, r: int, i: int) -> bool:
            if len(words[l]) <= i:
                return True

            parent = words[l][i]
            nextl, nextr = l, 0
            for j in range(l, r + 1):
                if len(words[j]) <= i:
                    return False

                cur = words[j][i]

                if parent != cur:
                    graph[parent].append(cur)
                    indegrees[cur] += 1
                    nextr = j - 1
                    if not dfs(nextl, nextr, i + 1):
                        return False
                    nextl = j
                parent = cur

            return dfs(nextl, r, i + 1)

        if not dfs(0, len(words) - 1, 0):
            return ""


        q = deque()
        for c, indegree in indegrees.items():
            if indegree == 0:
                q.append(c)

        visited = ""
        while q:
            node = q.popleft()
            visited += node
            for neighbor in graph[node]:
                indegrees[neighbor] -= 1
                if indegrees[neighbor] == 0:
                    q.append(neighbor)

        return visited if len(visited) == len(chars) else ""