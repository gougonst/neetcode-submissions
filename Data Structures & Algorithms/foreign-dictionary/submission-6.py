class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        n = len(words)
        graph = { c: set() for word in words for c in word }
        indegrees = { c: 0 for c in graph.keys() }

        for i in range(n - 1):
            w1, w2 = words[i], words[i + 1]

            minLen = min(len(w1), len(w2))
            if len(w2) < len(w1) and w1[:minLen] == w2:
                return ""

            for j in range(minLen):
                if w1[j] == w2[j]:
                    continue
                if w2[j] not in graph[w1[j]]:
                    graph[w1[j]].add(w2[j])
                    indegrees[w2[j]] += 1
                break

        q = deque()
        for c, indegree in indegrees.items():
            if indegree == 0:
                q.append(c)

        alienDict = ""
        while q:
            c = q.popleft()
            alienDict += c
            for nei in graph[c]:
                indegrees[nei] -= 1
                if indegrees[nei] == 0:
                    q.append(nei)

        return alienDict if len(alienDict) == len(graph) else ""