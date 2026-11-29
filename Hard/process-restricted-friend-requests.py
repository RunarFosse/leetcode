# Author: Runar Fosse
# Time complexity: O(n + mlog n + k)
# Space complexity: O(n + m + k)

class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        # Using Union-find
        m, k = len(restrictions), len(requests)
        
        # Keep friends connected in a UnionFind datastructure
        uf = UnionFind(n)

        # Iterate every restriction, banning their Union
        for person1, person2 in restrictions:
            uf.ban(person1, person2)
        
        # Then, iterate every friend request
        result = [True] * k
        for i, (person1, person2) in enumerate(requests):
            # If they are already friends, the request succeeds
            root1, root2 = uf.find(person1), uf.find(person2)
            if root1 == root2:
                continue
            
            # If they are banned, they cannot be merged
            if root1 in uf.bans[root2]:
                result[i] = False
                continue
            
            # Otherwise, make them friends
            uf.union(root1, root2)
        
        # Return the result of every friend request
        return result


# Union-Find implementation
# with union by rank and path compression
class UnionFind:
    def __init__(self, n: int):
        self.root = [i for i in range(n)]
        self.size = [1] * n

        # Keep a set of banned nodes which can't share a subtree
        self.bans = [set() for _ in range(n)]
    
    def find(self, i: int) -> int:
        if self.root[i] == i:
            return i
        
        self.root[i] = self.find(self.root[i])
        return self.root[i]
    
    def union(self, i1: int, i2: int) -> None:
        root1, root2 = self.find(i1), self.find(i2)
        if root1 == root2:
            return
        
        if self.size[root1] < self.size[root2]:
            root1, root2 = root2, root1
        
        self.root[root2] = root1
        self.size[root1] += self.size[root2]

        # Migrate every ban to the new root
        for ban in self.bans[root2]:
            self.ban(root1, ban)
            self.bans[ban].remove(root2)
        self.bans[root2].clear()

    def ban(self, i1: int, i2: int) -> None:
        self.bans[i1].add(i2)
        self.bans[i2].add(i1)
