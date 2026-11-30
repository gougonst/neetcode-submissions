class UnionFind:
    def __init__(self, n: int):
        self.roots = [i for i in range(n)]
        self.ranks = [0 for _ in range(n)]
        self.count = n


    def find(self, node: int) -> int:
        if node != self.roots[node]:
            self.roots[node] = self.find(self.roots[node])
        return self.roots[node]


    def union(self, x: int, y: int) -> None:
        xRoot, yRoot = self.find(x), self.find(y)
        if xRoot == yRoot:
            return

        if self.ranks[xRoot] == self.ranks[yRoot]:
            self.roots[xRoot] = yRoot
            self.ranks[yRoot] += 1
        elif self.ranks[xRoot] > self.ranks[yRoot]:
            self.roots[yRoot] = xRoot
        else:
            self.roots[xRoot] = yRoot
        self.count -= 1


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        uf = UnionFind(n)
        for edge in edges:
            uf.union(edge[0], edge[1])
        return uf.count
        