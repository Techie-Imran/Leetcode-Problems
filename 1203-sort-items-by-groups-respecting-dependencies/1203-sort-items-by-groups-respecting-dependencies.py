class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        
        def topological_sort(graph, indegree, nodes):
            queue = deque([i for i in range(nodes) if indegree[i] == 0])
            order = []
            while queue:
                curr = queue.popleft()
                order.append(curr)
                for nxt in graph[curr]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == nodes else []

        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1
        
        item_graph = defaultdict(list)
        item_indegree = [0] * n
        group_graph = defaultdict(list)
        group_indegree = [0] * group_id

        for curr_item in range(n):
            for prev_item in beforeItems[curr_item]:
                item_graph[prev_item].append(curr_item)
                item_indegree[curr_item] += 1

                if group[prev_item] != group[curr_item]:
                    group_graph[group[prev_item]].append(group[curr_item])
                    group_indegree[group[curr_item]] += 1

        item_order = topological_sort(item_graph, item_indegree, n)
        group_order = topological_sort(group_graph, group_indegree, group_id)

        if not item_order or not group_order:
            return []

        grouped_items = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)

        result = []
        for grp in group_order:
            result.extend(grouped_items[grp])
        
        return result
