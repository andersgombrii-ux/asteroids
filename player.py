import pygame
from circleshape import CircleShape
from constants import (
    PLAYER_RADIUS,
    LINE_WIDTH,
    PLAYER_TURN_SPEED,
    PLAYER_SPEED,
    PLAYER_SHOOT_SPEED,
    SHOT_RADIUS,
)
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        self.position += rotated_vector * PLAYER_SPEED * dt

    def shoot(self):
        # create a shot at the player's current position
        shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)

        # direction the player is facing
        direction = pygame.Vector2(0, 1).rotate(self.rotation)

        # set shot velocity
        shot.velocity = direction * PLAYER_SHOOT_SPEED
        # Debug: print info about created shot and its groups
        try:
            print(
                f"[Player] shot created at ({shot.position.x:.1f},{shot.position.y:.1f})"
                f" vel=({shot.velocity.x:.1f},{shot.velocity.y:.1f}) groups={shot.groups()}"
            )
        except Exception:
            pass

    def update(self, dt):
        keys = pygame.key.get_pressed()

        # Rotate
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)

        # Move
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)

        # Shoot (spacebar)
        if keys[pygame.K_SPACE]:
            self.shoot()