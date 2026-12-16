import pygame


class Player:
    def __init__(self, x, y, size, speed, color):
        self.rect = pygame.Rect(x, y, size, size)
        self.speed = speed
        self.color = color

    def move(self, keys, screen_rect):
        dx = 0
        dy = 0

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx += 1
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            dy -= 1
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            dy += 1

        self.rect.x += dx * self.speed
        self.rect.y += dy * self.speed
        self.rect.clamp_ip(screen_rect)

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)
