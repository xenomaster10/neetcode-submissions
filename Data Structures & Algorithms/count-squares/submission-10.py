from collections import defaultdict


class CountSquares:

    def __init__(self):
        self.points = defaultdict(int)

    def add(self, point: list[int]) -> None:
        self.points[(point[0], point[1])] += 1

    def count(self, point: list[int]) -> int:
        qx, qy = point[0], point[1]
        total = 0

        for (px, py), freq_p in self.points.items():
            # Must form a non-degenerate square diagonal:
            # equal horizontal & vertical distances, and side length > 0
            if abs(qx - px) == abs(qy - py) and qx != px:
                p1 = (qx, py)
                p2 = (px, qy)
                total += freq_p * self.points.get(p1,0) * self.points.get(p2,0)

        return total
