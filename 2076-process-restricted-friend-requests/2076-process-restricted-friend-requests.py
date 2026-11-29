class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

        parent = list(range(n))

        def find(i):
            if parent[i] == i:
                return i
            parent[i] = find(parent[i])
            return parent[i]

        result = []
        for u, v in requests:
            leader_u = find(u)
            leader_v = find(v)
            if leader_u == leader_v:
                result.append(True)
                continue

            connect = True
            for x, y in restrictions:
                leader_x = find(x)
                leader_y = find(y)
                if (leader_x == leader_u and leader_y == leader_v) or (leader_y == leader_u and leader_x == leader_v):
                   connect = False
                   break
            if connect:
                parent[leader_u] = leader_v
                result.append(True)
            else:
                result.append(False)
        return result