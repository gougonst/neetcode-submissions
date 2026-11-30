class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)
        indegrees = [ 0 for _ in range(numCourses) ]

        for child, parent in prerequisites:
            graph[parent].append(child)
            indegrees[child] += 1

        q = deque()

        for i, indegree in enumerate(indegrees):
            if indegree == 0:
                q.append(i)

        finished = 0
        while q:
            parent = q.popleft()
            finished += 1
            for child in graph[parent]:
                indegrees[child] -= 1
                if indegrees[child] == 0:
                    q.append(child)

        return finished == numCourses