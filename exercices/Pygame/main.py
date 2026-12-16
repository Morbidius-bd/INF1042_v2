import pygame
from player import Player
from settings import (
    BACKGROUND_COLOR,
    FPS,
    HEIGHT,
    PLAYER_COLOR,
    PLAYER_SIZE,
    PLAYER_SPEED,
    WIDTH,
)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Jeu 2D - Version 1")
    clock = pygame.time.Clock()

    player = Player(
        x=WIDTH // 2 - PLAYER_SIZE // 2,
        y=HEIGHT // 2 - PLAYER_SIZE // 2,
        size=PLAYER_SIZE,
        speed=PLAYER_SPEED,
        color=PLAYER_COLOR,
    )

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        player.move(keys, screen.get_rect())

        screen.fill(BACKGROUND_COLOR)
        player.draw(screen)
        pygame.display.flip()

        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
