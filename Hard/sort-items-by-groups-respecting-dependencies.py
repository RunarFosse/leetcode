# Author: Runar Fosse
# Time complexity: O(n + k)
# Space complexity: O(n + k)

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        # Using topological sorting

        # First, assign every ungrouped item a unique group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        
        # Then, create an item and group graph, counting indegrees for both
        adjls, indegrees = [[] for _ in range(n)], [0] * n
        adjlsGroup, indegreesGroup = [[] for _ in range(m)], [0] * m
        for i in range(n):
            # Connecting items that appear before each other
            for j in beforeItems[i]:
                adjls[j].append(i)
                indegrees[i] += 1

                # And groups that appear before each other
                if group[i] != group[j]:
                    adjlsGroup[group[j]].append(group[i])
                    indegreesGroup[group[i]] += 1
        
        # Then, perform topological sort based on item ordering
        items, queue = [], deque([i for i in range(n) if indegrees[i] == 0])
        while queue:
            i = queue.popleft()
            items.append(i)

            for neighbour in adjls[i]:
                indegrees[neighbour] -= 1
                if indegrees[neighbour] == 0:
                    queue.append(neighbour)
        
        # And, perform topological sort based on group ordering
        groups, queue = [], deque([i for i in range(m) if indegreesGroup[i] == 0])
        while queue:
            i = queue.popleft()
            groups.append(i)

            for neighbour in adjlsGroup[i]:
                indegreesGroup[neighbour] -= 1
                if indegreesGroup[neighbour] == 0:
                    queue.append(neighbour)

        # If either ordering is not full, their graphs contain a cycle
        if len(items) < n or len(groups) < m:
            # If so, there exists no solution
            return []
        
        # Finally, put the items in the correct item order, and then group order
        solution, order = [], [[] for _ in range(m)]
        for i in items:
            order[group[i]].append(i)
        for i in groups:
            solution.extend(order[i])

        # Returning this solution
        return solution
