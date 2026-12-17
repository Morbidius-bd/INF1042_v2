from snake_settings import SPACE_SIZE, BODY_PARTS, SNAKE_COLOR, INVULN_COLOR

class Snake:
    def __init__(self, canvas):
        self.canvas = canvas
        self.body_size = BODY_PARTS
        self.coordinates = []
        self.squares = []
        self.invulnerable = False

        for i in range(0, BODY_PARTS):
            self.coordinates.append([0, 0])

        for x, y in self.coordinates:
            square = self.canvas.create_rectangle(
                x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR, tag="snake"
            )
            self.squares.append(square)

    def add_head(self, x, y):
        self.coordinates.insert(0, (x, y))
        color = INVULN_COLOR if self.invulnerable else SNAKE_COLOR
        square = self.canvas.create_rectangle(
            x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=color
        )
        self.squares.insert(0, square)

    def remove_tail(self):
        del self.coordinates[-1]
        self.canvas.delete(self.squares[-1])
        del self.squares[-1]
