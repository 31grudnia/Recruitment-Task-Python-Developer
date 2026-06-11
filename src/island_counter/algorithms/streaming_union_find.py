from typing import Generator
from island_counter.algorithms.base import BaseStreamAlgorithm


class StreamingUnionFind(BaseStreamAlgorithm):


    def __init__(self, include_diagonals: bool = True) -> None:
        self._include_diagonals = include_diagonals


    def count_islands_stream(self, row_generator: Generator[list[int], None, None]) -> int:
        parent: dict[int, int] = {}
        next_label = 1
        island_count = 0

        def find(i: int) -> int:
            """
            Finds the root of the set containing element i with path compression.
            """
            path = []
            while parent[i] != i:
                path.append(i)
                i = parent[i]
            # flatten the tree structures
            for node in path:
                parent[node] = i
            return i

        def union(i: int, j: int) -> None:
            """
            Unions the sets containing elements i and j
            """
            nonlocal island_count
            root_i = find(i)
            root_j = find(j)
            if root_i != root_j:
                parent[root_i] = root_j
                # two separate islands are merged, decrement the total island count
                island_count -= 1

        previous_row_labels: list[int | None] = []

        for row in row_generator:
            cols = len(row)
            current_row_labels: list[int | None] = [None] * cols

            for c in range(cols):
                if row[c] == 1:
                    current_label = next_label
                    current_row_labels[c] = current_label
                    parent[current_label] = current_label
                    island_count += 1
                    next_label += 1

                    if c > 0 and row[c - 1] == 1:
                        left_label = current_row_labels[c - 1]
                        if left_label is not None:
                            union(current_label, left_label)

                    if previous_row_labels and previous_row_labels[c] is not None:
                        top_label = previous_row_labels[c]
                        if top_label is not None:
                            union(current_label, top_label)

                    if self._include_diagonals and previous_row_labels:
                        if c > 0 and previous_row_labels[c - 1] is not None:
                            tl_label = previous_row_labels[c - 1]
                            if tl_label is not None:
                                union(current_label, tl_label)
                        if c < cols - 1 and previous_row_labels[c + 1] is not None:
                            tr_label = previous_row_labels[c + 1]
                            if tr_label is not None:
                                union(current_label, tr_label)

            # active label garbage collection
            active_labels = {lbl for lbl in current_row_labels if lbl is not None}
            
            new_parent: dict[int, int] = {}
            for lbl in active_labels:
                root = find(lbl)
                new_parent[lbl] = root
                new_parent[root] = root
            
            parent = new_parent
            previous_row_labels = current_row_labels

        return island_count