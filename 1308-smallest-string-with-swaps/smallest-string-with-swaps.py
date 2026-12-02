import collections


class Solution:
    """Solves LeetCode 1202: Smallest String With Swaps."""

    __slots__ = ()

    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        """Finds the lexicographically smallest string reachable via swap pairs.

        Swapping characters at arbitrary pairs of indices defines an equivalence
        relation. Any set of indices belonging to the same connected component
        can be permuted into any arbitrary order. Thus, for each connected
        component, sorting its characters in ascending order and placing them
        back into the component's sorted index positions produces the optimal
        lexicographical configuration.

        Implements Disjoint Set Union (DSU) with inlined path halving and union
        by rank to group indices without function-call overhead. Isolated
        indices (components of size 1) are skipped entirely, retaining their
        original characters in-place.

        Args:
            s: The source string consisting of lowercase English letters.
            pairs: A list of index pairs [a, b] that may be swapped.

        Returns:
            The lexicographically smallest string obtainable.
        """
        # Fast path: if no swaps are available or string is trivial, return s.
        if not pairs or len(s) <= 1:
            return s

        n: int = len(s)
        parent: list[int] = list(range(n))
        rank: list[int] = [0] * n

        # Inlined Disjoint Set Union with path halving and union by rank.
        for u, v in pairs:
            while u != parent[u]:
                parent[u] = parent[parent[u]]
                u = parent[u]
            while v != parent[v]:
                parent[v] = parent[parent[v]]
                v = parent[v]

            if u != v:
                ru = rank[u]
                rv = rank[v]
                if ru < rv:
                    parent[u] = v
                elif ru > rv:
                    parent[v] = u
                else:
                    parent[v] = u
                    rank[u] = ru + 1

        # Group indices by root component. An index where parent[i] == i and
        # rank[i] == 0 was never involved in any successful union, guaranteeing
        # component size 1 (the character never moves).
        groups: collections.defaultdict[int, list[int]] = (
            collections.defaultdict(list)
        )
        for i in range(n):
            if parent[i] == i and rank[i] == 0:
                continue

            root = i
            while root != parent[root]:
                parent[root] = parent[parent[root]]
                root = parent[root]

            groups[root].append(i)

        # Fast path: if no multi-element components formed, no swaps occurred.
        if not groups:
            return s

        res: list[str] = list(s)

        # For each component, indices in groups[root] are already strictly
        # ascending because range(n) was iterated monotonically. Sort the
        # constituent characters in C and write back to res.
        for idx_list in groups.values():
            chars = [s[idx] for idx in idx_list]
            chars.sort()
            for idx, ch in zip(idx_list, chars):
                res[idx] = ch

        return "".join(res)