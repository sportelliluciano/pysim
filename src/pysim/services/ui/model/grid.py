class Grid:
    def __init__(self):
        self.grid = {}

    def add(self, node, x, y):
        if (x, y) in self.grid:
            raise ValueError(f"Stepping over another node {self.grid[(x, y)]!r}")

        self.grid[(x, y)] = node

    def find_free_spot(self, ideal_x, ideal_y):
        queue = [(ideal_x, ideal_y)]
        visited = set()

        while queue:
            x, y = queue.pop(0)
            if (x, y) not in self.grid:
                return x, y

            visited.add((x, y))
            for dx, dy in ((0, 1), (1, 0), (-1, 0), (0, -1)):
                if (x + dx, y + dy) in visited:
                    continue

                queue.append((x + dx, y + dy))

    def __iter__(self):
        for position, node in self.grid.items():
            yield node, position
