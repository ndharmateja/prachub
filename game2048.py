from enum import Enum

class Direction(Enum):
    LEFT = "left"
    RIGHT = "right"
    UP = "up"
    DOWN = "down"

class VirtualLine:
    def __init__(self, board, direction: Direction, line_index: int):
        self.board = board
        self.direction = direction
        self.line_index = line_index
        self.n = len(board)

    # Gets the coordinates at index 'k' in the virtual line at index 'line_index'
    def _get_coordinates(self, k):
        # If the direction is left we need to traverse from left to right
        # If the direction is right we need to traverse from right to left
        if self.direction == Direction.LEFT:
            return self.line_index, k
        if self.direction == Direction.RIGHT:
            return self.line_index, self.n - k - 1

        # If the direction is up we need to traverse from top to bottom
        # If the direction is down we need to traverse from bottom to top
        if self.direction == Direction.UP:
            return k, self.line_index
        if self.direction == Direction.DOWN:
            return self.n - k - 1, self.line_index

    def __setitem__(self, k, value):
        r, c = self._get_coordinates(k)
        self.board[r][c] = value

    def __getitem__(self, k):
        r, c = self._get_coordinates(k)
        return board[r][c]
    
    def __len__(self):
        return self.n

class Game:
    def __init__(self, board):
        self.board = board
        self.n = len(board)

    def move(self, direction_str: str):
        try:
            direction = Direction(direction_str.lower())
        except ValueError:
            print(f"Invalid direction: {direction_str}")
            return
        for line_index in range(self.n):
            self._merge_one_row_left(VirtualLine(board, direction, line_index))

    # This method doesn't have any idea about whether it's is traversing a row/col
    # or in what direction
    def _merge_one_row_left(self, line: VirtualLine):
        # i keeps track of the next element that we have to see
        # slot keeps track of the where the next element needs to go
        slot = 0
        i = 0
        while i < self.n:
            # Skip all the zero elements
            if line[i] == 0:
                i += 1
                continue

            # i points to the non-zero "first" element of the merge
            # at this point
            # Find the next (non zero) element to merge with this
            num_i = line[i]
            j = i + 1
            while j < self.n and line[j] == 0:
                j += 1

            # If we reached the end before finding the next non-zero element
            # we can put row[i] in the slot and break the loop
            if j == self.n:
                line[slot] = line[i]
                slot += 1
                break

            # At this point 'j' points to the element that can be merged with row[i]
            # If both elements are same we can merge and put the result in the slot
            # and go to the next iteration
            # i will point to j+1 for the next iteration for the starting to look
            # for the next element
            num_j = line[j]
            if num_i == num_j:
                line[slot] = num_i + num_j
                slot += 1
                i = j + 1
                continue

            # At this point, row[i] and row[j] aren't same
            # So we can place row[i] so that we can use row[j] as the first
            # element in the next iteration
            line[slot] = num_i
            slot += 1
            i = j

        # At this point slot points to the index after the last element
        # was placed
        # So we can make the range [slot, n) zeros
        for i in range(slot, self.n):
            line[i] = 0

    def __str__(self):
        lines = []
        for row in self.board:
            row_str = "  ".join(f"{val:4d}" if val != 0 else "   ." for val in row)
            lines.append(row_str)
        return "Board:\n" + "\n".join(lines)
    
board = [
    [2, 2, 2, 4],
    [2, 0, 2, 4],
    [4, 4, 8, 8],
    [0, 2, 4, 8]
]

g = Game(board)
print(g)
g.move("Left")
print(g)
g.move("DOwn")
print(g)
g.move("rIghT")
print(g)
g.move("UP")
print(g)