import pygame


class Player:
    def __init__(self, x, y, size, speed, color, gravity, jump_speed, lives, invuln_duration):
        self.rect = pygame.Rect(x, y, size, size)
        self.pos = pygame.math.Vector2(float(x), float(y))
        self.speed = speed
        self.color = color
        self.gravity = gravity
        self.jump_speed = jump_speed

        self.velocity_y = 0.0
        self.on_ground = False
        self.lives = lives
        self.invuln_timer = 0.0

    def jump(self):
        if self.on_ground:
            self.velocity_y = self.jump_speed
            self.on_ground = False

    def take_damage(self, amount=1):
        if self.invuln_timer <= 0.0:
            self.lives = max(0, self.lives - amount)
            self.invuln_timer = self.invuln_duration

    def is_invincible(self):
        return self.invuln_timer > 0.0

    def update(self, keys, dt, screen_rect, ground_y):
        # Mise à jour de l'invincibilité
        if self.invuln_timer > 0.0:
            self.invuln_timer = max(0.0, self.invuln_timer - dt)

        # Déplacement horizontal
        dir_x = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a] or keys[pygame.K_q]:
            dir_x -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dir_x += 1

        self.pos.x += dir_x * self.speed * dt
        self.rect.x = round(self.pos.x)
        self.rect.clamp_ip(screen_rect)
        self.pos.x = float(self.rect.x)

        # Gravité et déplacement vertical
        self.velocity_y += self.gravity * dt
        self.pos.y += self.velocity_y * dt
        self.rect.y = round(self.pos.y)

        # Réinitialisation au sol
        if self.rect.bottom >= ground_y:
            self.rect.bottom = ground_y
            self.pos.y = float(self.rect.y)
            self.velocity_y = 0.0
            self.on_ground = True

    def draw(self, surface):
        if self.is_invincible() and int(self.invuln_timer * 10) % 2 == 0:
            return
        pygame.draw.rect(surface, self.color, self.rect)