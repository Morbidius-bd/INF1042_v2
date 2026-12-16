import random
import pygame
from player import Player
from settings import (
    BACKGROUND_COLOR,
    COIN_COLOR,
    COIN_SIZE,
    FPS,
    HEIGHT,
    HUD_MARGIN,
    PLAYER_COLOR,
    PLAYER_SIZE,
    PLAYER_SPEED,
    TEXT_COLOR,
    WIDTH,
)


def spawn_coin(screen_rect, coin_size):
    max_x = max(0, screen_rect.width - coin_size)
    max_y = max(0, screen_rect.height - coin_size)
    x = random.randint(0, max_x)
    y = random.randint(0, max_y)
    return pygame.Rect(x, y, coin_size, coin_size)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Jeu 2D - Version 2")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 32)

    player = Player(
        x=WIDTH // 2 - PLAYER_SIZE // 2,
        y=HEIGHT // 2 - PLAYER_SIZE // 2,
        size=PLAYER_SIZE,
        speed=PLAYER_SPEED,
        color=PLAYER_COLOR,
    )

    coin_rect = spawn_coin(screen.get_rect(), COIN_SIZE)
    score = 0

    running = True
    while running:
        dt = clock.tick(FPS) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        player.move(keys, dt, screen.get_rect())
        
        if player.rect.colliderect(coin_rect):
            score += 1
            coin_rect = spawn_coin(screen.get_rect(), COIN_SIZE)

        screen.fill(BACKGROUND_COLOR)
        pygame.draw.rect(screen, COIN_COLOR, coin_rect, border_radius=6)
        player.draw(screen)

        score_surf = font.render(f"Score : {score}", True, TEXT_COLOR)
        screen.blit(score_surf, (HUD_MARGIN, HUD_MARGIN))

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
