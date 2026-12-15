class Solution:
    """Solves LeetCode 1992: Find All Groups of Farmland."""

    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        """Finds the bounding coordinates [r1, c1, r2, c2] of each farmland.

        Skips all-zero rows in C via '1 not in row', jumps directly across
        forested and farmland spans using C-level row.index(1, col) and
        row.index(0, c1 + 1), and zeroes out lower rectangle rows in place via
        equal-length slice assignment so every remaining 1 is a top-left
        corner.

        Args:
            land: An m x n binary matrix where 0 represents forested land and
                1 represents rectangular groups of farmland
                (1 <= m, n <= 300).

        Returns:
            A list of 4-element lists [r1, c1, r2, c2] representing the
            top-left and bottom-right coordinates of each farmland group.
        """
        num_rows = len(land)
        num_cols = len(land[0])
        farmlands: list[list[int]] = []

        for r1, row in enumerate(land):
            if 1 not in row:
                continue

            col = 0
            while col < num_cols:
                try:
                    c1 = row.index(1, col)
                except ValueError:
                    break

                try:
                    c_end = row.index(0, c1 + 1)
                except ValueError:
                    c_end = num_cols

                r2 = r1
                if r1 + 1 < num_rows and land[r1 + 1][c1]:
                    zero_slice = [0] * (c_end - c1)
                    while r2 + 1 < num_rows and land[r2 + 1][c1]:
                        r2 += 1
                        land[r2][c1:c_end] = zero_slice

                farmlands.append([r1, c1, r2, c_end - 1])
                col = c_end + 1

        return farmlands