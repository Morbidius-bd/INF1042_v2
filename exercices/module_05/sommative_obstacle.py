import random
from snake_settings import GAME_WIDTH, GAME_HEIGHT, SPACE_SIZE, OBSTACLE_COLOR

class ObstacleManager:
    def __init__(self, canvas):
        self.canvas = canvas
        self.coordinates = []

    def spawn_obstacle(self, snake_coordinates, food_coordinates):
        head_x, head_y = snake_coordinates[0]

        while True:
            x = random.randint(0, (GAME_WIDTH // SPACE_SIZE) - 1) * SPACE_SIZE
            y = random.randint(0, (GAME_HEIGHT // SPACE_SIZE) - 1) * SPACE_SIZE

            too_close_to_head = abs(x - head_x) <= SPACE_SIZE and abs(y - head_y) <= SPACE_SIZE

            if (
                [x, y] not in snake_coordinates
                and (x, y) not in snake_coordinates
                and [x, y] != food_coordinates
                and [x, y] not in self.coordinates
                and not too_close_to_head
            ):
                self.coordinates.append([x, y])
                self.canvas.create_rectangle(
                    x, y, x + SPACE_SIZE, y + SPACE_SIZE,
                    fill=OBSTACLE_COLOR,
                    tag="obstacle"
                )
                break
