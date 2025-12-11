import enum


class Orientation(enum.Enum):
    North = "n"
    East = "e"
    South = "s"
    West = "w"

    def dx(self):
        return {
            Orientation.North: 0,
            Orientation.East: -1,
            Orientation.South: 0,
            Orientation.West: 1,
        }[self]

    def dy(self):
        return {
            Orientation.North: 1,
            Orientation.East: 0,
            Orientation.South: -1,
            Orientation.West: 0,
        }[self]

    def __str__(self):
        return self.value
