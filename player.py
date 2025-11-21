import pygame
from circleshape import CircleShape
from constants import (
    PLAYER_RADIUS,
    LINE_WIDTH,
    PLAYER_SHOOT_COOLDOWN_SECONDS,
    PLAYER_TURN_SPEED,
    PLAYER_SPEED,
    PLAYER_SHOOT_SPEED,
    SHOT_RADIUS,
)
from shot import Shot


class Player(CircleShape):
    def __init__(self, x, y, shots_group, updatable_group, drawable_group):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0

        # store groups
        self.shots_group = shots_group
        self.updatable_group = updatable_group
        self.drawable_group = drawable_group

        # cooldown timer (seconds)
        self.shoot_cooldown = 0.0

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
        # Only shoot if cooldown has expired
        if self.shoot_cooldown > 0:
            return

        # Reset cooldown
        self.shoot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

        # Create and configure shot
        shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)

        direction = pygame.Vector2(0, 1).rotate(self.rotation)
        shot.velocity = direction * PLAYER_SHOOT_SPEED

        # Add to sprite groups
        shot.add(self.shots_group, self.updatable_group, self.drawable_group)

        # Optional debug
        # print(
        #     f"[Player] shot created at ({shot.position.x:.1f},{shot.position.y:.1f}) "
        #     f"vel=({shot.velocity.x:.1f},{shot.velocity.y:.1f}) groups={shot.groups()}"
        # )

    def update(self, dt):
        # decrement cooldown
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= dt
            if self.shoot_cooldown < 0:
                self.shoot_cooldown = 0

        keys = pygame.key.get_pressed()

        # rotation
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)

        # movement
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)

        # shooting
        if keys[pygame.K_SPACE]:
            self.shoot()