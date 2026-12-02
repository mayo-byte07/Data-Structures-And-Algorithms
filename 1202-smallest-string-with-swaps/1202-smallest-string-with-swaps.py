class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            root_a = find(a)
            root_b = find(b)
            if root_a != root_b:
                if rank[root_a] < rank[root_b]:
                    parent[root_a] = root_b
                elif rank[root_a] > rank[root_b]:
                    parent[root_b] = root_a
                else:
                    parent[root_b] = root_a
                    rank[root_a] += 1

        for a, b in pairs:
            union(a, b)

        comp_indices = {}
        for i in range(n):
            root = find(i)
            if root not in comp_indices:
                comp_indices[root] = []
            comp_indices[root].append(i)

        ans = [''] * n
        for indices in comp_indices.values():
            chars = sorted(s[i] for i in indices)
            for idx, ch in zip(indices, chars):
                ans[idx] = ch

        return "".join(ans)