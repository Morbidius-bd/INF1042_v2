import pygame


class Player:
    def __init__(self, x, y, size, speed, color):
        self.rect = pygame.Rect(x, y, size, size)
        self.pos = pygame.math.Vector2(x, y)
        self.speed = speed
        self.color = color

    def move(self, keys, dt, screen_rect):
        direction = pygame.math.Vector2(0, 0)

        if keys[pygame.K_LEFT] or keys[pygame.K_a] or keys[pygame.K_q]:
            direction.x -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            direction.x += 1
        if keys[pygame.K_UP] or keys[pygame.K_w] or keys[pygame.K_z]:
            direction.y -= 1
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            direction.y += 1

        if direction.length_squared() > 0:
            direction = direction.normalize()

        self.pos += direction * self.speed * dt
        self.rect.topleft = (round(self.pos.x), round(self.pos.y))
        self.rect.clamp_ip(screen_rect)
        self.pos.x = self.rect.x
        self.pos.y = self.rect.y

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)