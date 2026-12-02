# Author: Runar Fosse
# Time complexity: O(m + nlog n)
# Space complexity: O(n)

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        # Using Union-Find
        n = len(s)

        # Use Union-Find to find connected index components
        uf = UnionFind(n)
        for a, b in pairs:
            uf.merge(a, b)
        
        components = defaultdict(list)
        for i in range(n):
            root = uf.find(i)
            components[root].append(i)
        
        # Then, for each component
        result = list(s)
        for component in components.values():
            # Sort it in ascending lexicographic order
            ordered = sorted(s[i] for i in component)
            for i, c in zip(component, ordered):
                result[i] = c
        
        # Finally, return the resulting string
        return "".join(result)


# Union-Find implementation
# with union by rank and path compression
class UnionFind:
    def __init__(self, n: int):
        self.root = [i for i in range(n)]
        self.size = [1 for _ in range(n)]
    
    def find(self, node: int) -> int:
        if self.root[node] == node:
            return node
        
        self.root[node] = self.find(self.root[node])
        return self.root[node]
    
    def merge(self, node1: int, node2: int) -> None:
        parent1, parent2 = self.find(node1), self.find(node2)
        if parent1 == parent2:
            return
        
        if self.size[parent2] > self.size[parent1]:
            parent1, parent2 = parent2, parent1
        
        self.root[parent2] = parent1
        self.size[parent1] += self.size[parent2]
