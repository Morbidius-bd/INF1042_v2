import random
from snake_settings import GAME_WIDTH, GAME_HEIGHT, SPACE_SIZE, FOOD_COLOR

class Food:
    def __init__(self, canvas, blocked_coords=None):
        self.canvas = canvas
        if blocked_coords is None:
            blocked_coords = []

        while True:
            x = random.randint(0, (GAME_WIDTH // SPACE_SIZE) - 1) * SPACE_SIZE
            y = random.randint(0, (GAME_HEIGHT // SPACE_SIZE) - 1) * SPACE_SIZE

            if [x, y] not in blocked_coords and (x, y) not in blocked_coords:
                self.coordinates = [x, y]
                break

        self.canvas.create_oval(
            x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=FOOD_COLOR, tag="food"
        )
