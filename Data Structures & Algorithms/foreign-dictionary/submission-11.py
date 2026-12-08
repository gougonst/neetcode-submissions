class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        n = len(words)

        graph: dict[str, set[str]] = { c: set() for word in words for c in word }
        indegrees: dict[str, int] = { c: 0 for c in graph.keys() }

        for i in range(n - 1):
            word1, word2 = words[i], words[i + 1]

            minLen = min(len(word1), len(word2))
            if len(word1) > minLen and word2 == word1[:minLen]:
                return ""

            for c1, c2 in zip(word1, word2):
                if c1 != c2:
                    if c2 not in graph[c1]:
                        graph[c1].add(c2)
                        indegrees[c2] += 1
                    break

        q = deque()
        for c, indegree in indegrees.items():
            if indegree == 0:
                q.append(c)

        dictionary = ""
        while q:
            c = q.popleft()
            dictionary += c
            for nei in graph[c]:
                indegrees[nei] -= 1
                if indegrees[nei] == 0:
                    q.append(nei)
        
        return dictionary if len(dictionary) == len(graph) else ""
