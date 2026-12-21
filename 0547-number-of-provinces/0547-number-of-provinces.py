class Solution:
    def findCircleNum(self, isConnected: list[list[int]]) -> int:
        n = len(isConnected)
        visited = set()
        count = 0

        def dfs(node):
            visited.add(node)

            for neighbour in range(n):
                if isConnected[node][neighbour] == 1 and neighbour not in visited:
                    dfs(neighbour)

        for i in range(n):
            if i not in visited:
                count += 1
                dfs(i)

        return count