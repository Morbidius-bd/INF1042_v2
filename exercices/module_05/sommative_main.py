from tkinter import *
from snake_settings import *
from sommative_snake import Snake
from sommative_food import Food
from sommative_obstacle import ObstacleManager

def invuln(event=None):
    if not snake.invulnerable:
        snake.invulnerable = True
        label.config(text=f"Score:{score} (INVULN)")
        window.after(3000, stop_invuln)

def stop_invuln():
    snake.invulnerable = False
    label.config(text=f"Score:{score}")

def next_turn(snake, food):
    x, y = snake.coordinates[0]

    if direction == "up":
        y -= SPACE_SIZE
    elif direction == "down":
        y += SPACE_SIZE
    elif direction == "left":
        x -= SPACE_SIZE
    elif direction == "right":
        x += SPACE_SIZE

    snake.add_head(x, y)

    if x == food.coordinates[0] and y == food.coordinates[1]:
        global score, current_speed
        score += 1
        current_speed = max(MIN_SPEED, current_speed - 2)

        status = " (INVULN)" if snake.invulnerable else ""
        label.config(text=f"Score:{score}{status}")

        canvas.delete("food")

        if score % 3 == 0:
            obstacles.spawn_obstacle(snake.coordinates, food.coordinates)

        blocked = snake.coordinates + obstacles.coordinates
        food = Food(canvas, blocked)
    else:
        snake.remove_tail()

    if check_collisions(snake):
        game_over()
    else:
        window.after(current_speed, next_turn, snake, food)

def change_direction(new_direction):
    global direction

    if new_direction == "left" and direction != "right":
        direction = new_direction
    elif new_direction == "right" and direction != "left":
        direction = new_direction
    elif new_direction == "up" and direction != "down":
        direction = new_direction
    elif new_direction == "down" and direction != "up":
        direction = new_direction

def check_collisions(snake):
    x, y = snake.coordinates[0]

    if x < 0 or x >= GAME_WIDTH or y < 0 or y >= GAME_HEIGHT:
        return True

    if not snake.invulnerable:
        for body_part in snake.coordinates[1:]:
            if x == body_part[0] and y == body_part[1]:
                return True

        for obs_x, obs_y in obstacles.coordinates:
            if x == obs_x and y == obs_y:
                return True

    return False

def game_over():
    canvas.delete(ALL)
    canvas.create_text(
        canvas.winfo_width() / 2,
        canvas.winfo_height() / 2,
        font=('consolas', 70),
        text="GAME OVER",
        fill="red",
        tag="gameover"
    )

window = Tk()
window.title("Snake game")
window.resizable(False, False)

score = 0
direction = 'down'
current_speed = SPEED

label = Label(window, text=f"Score:{score}", font=('consolas', 40))
label.pack()

canvas = Canvas(window, bg=BACKGROUND_COLOR, height=GAME_HEIGHT, width=GAME_WIDTH)
canvas.pack()

window.update()

window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

x = int((screen_width / 2) - (window_width / 2))
y = int((screen_height / 2) - (window_height / 2))

window.geometry(f"{window_width}x{window_height}+{x}+{y}")

window.bind('<Left>', lambda event: change_direction('left'))
window.bind('<Right>', lambda event: change_direction('right'))
window.bind('<Up>', lambda event: change_direction('up'))
window.bind('<Down>', lambda event: change_direction('down'))
window.bind('<space>', invuln)

snake = Snake(canvas)
obstacles = ObstacleManager(canvas)
food = Food(canvas, snake.coordinates)

next_turn(snake, food)

window.mainloop()
