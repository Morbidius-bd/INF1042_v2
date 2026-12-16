import random
import pygame
from player import Player
from settings import (
    BACKGROUND_COLOR,
    COIN_COLOR,
    COIN_SIZE,
    ENEMY_COLOR,
    ENEMY_HEIGHT,
    ENEMY_MAX_X,
    ENEMY_MIN_X,
    ENEMY_SPEED,
    ENEMY_WIDTH,
    FPS,
    GRAVITY,
    GROUND_COLOR,
    GROUND_Y,
    HEIGHT,
    HUD_MARGIN,
    INVULN_DURATION,
    JUMP_SPEED,
    PLAYER_COLOR,
    PLAYER_LIVES,
    PLAYER_SIZE,
    PLAYER_SPEED,
    TEXT_COLOR,
    WIDTH,
)


class PatrolEnemy:
    def __init__(self, x, y, width, height, min_x, max_x, speed, color):
        self.rect = pygame.Rect(x, y, width, height)
        self.pos = pygame.math.Vector2(float(x), float(y))
        self.min_x = min_x
        self.max_x = max_x
        self.speed = speed
        self.color = color
        self.direction = 1

    def update(self, dt):
        self.pos.x += self.direction * self.speed * dt
        self.rect.x = round(self.pos.x)

        if self.rect.right >= self.max_x:
            self.rect.right = self.max_x
            self.pos.x = float(self.rect.x)
            self.direction = -1
        elif self.rect.left <= self.min_x:
            self.rect.left = self.min_x
            self.pos.x = float(self.rect.x)
            self.direction = 1

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)


def spawn_coin(screen_rect, coin_size, ground_y):
    max_x = max(0, screen_rect.width - coin_size)
    min_y = max(60, ground_y - 180)
    max_y = max(min_y, ground_y - coin_size)
    x = random.randint(0, max_x)
    y = random.randint(min_y, max_y)
    return pygame.Rect(x, y, coin_size, coin_size)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Jeu 2D - Version 2")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 32)

    player = Player(
        x=WIDTH // 2 - PLAYER_SIZE // 2,
        y=GROUND_Y - PLAYER_SIZE,
        size=PLAYER_SIZE,
        speed=PLAYER_SPEED,
        color=PLAYER_COLOR,
        gravity=GRAVITY,
        jump_speed=JUMP_SPEED,
        lives=PLAYER_LIVES,
        invuln_duration=INVULN_DURATION,
    )

    enemy = PatrolEnemy(
        x=ENEMY_MIN_X,
        y=GROUND_Y - ENEMY_HEIGHT,
        width=ENEMY_WIDTH,
        height=ENEMY_HEIGHT,
        min_x=ENEMY_MIN_X,
        max_x=ENEMY_MAX_X,
        speed=ENEMY_SPEED,
        color=ENEMY_COLOR,
    )

    coin_rect = spawn_coin(screen.get_rect(), COIN_SIZE, GROUND_Y)
    score = 0

    running = True
    while running:
        dt = clock.tick(FPS) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w, pygame.K_z):
                    player.jump()

        keys = pygame.key.get_pressed()
        player.update(keys, dt, screen.get_rect(), GROUND_Y)
        enemy.update(dt)

        if player.rect.colliderect(coin_rect):
            score += 1
            coin_rect = spawn_coin(screen.get_rect(), COIN_SIZE, GROUND_Y)

        if not player.is_invincible() and player.rect.colliderect(enemy.rect):
            player.take_damage(1)

        screen.fill(BACKGROUND_COLOR)
        pygame.draw.rect(screen, GROUND_COLOR, (0, GROUND_Y, WIDTH, HEIGHT - GROUND_Y))
        pygame.draw.rect(screen, COIN_COLOR, coin_rect, border_radius=6)
        enemy.draw(screen)
        player.draw(screen)

        hud_text = f"Score : {score}   |   Vies : {player.lives}"
        hud_surf = font.render(hud_text, True, TEXT_COLOR)
        screen.blit(hud_surf, (HUD_MARGIN, HUD_MARGIN))

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()