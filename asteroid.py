import pygame
import random  # NEW
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event  # NEW


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            (self.position.x, self.position.y),
            self.radius,
            LINE_WIDTH,
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        # This asteroid is always destroyed
        self.kill()

        # Small asteroid: just disappear
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # Log the split
        log_event("asteroid_split")

        # Pick a random angle between 20 and 50 degrees
        angle = random.uniform(20, 50)

        # Create two new velocity vectors rotated from the original
        vel1 = self.velocity.rotate(angle)
        vel2 = self.velocity.rotate(-angle)

        # New radius is smaller
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Position for the new asteroids (same as this one)
        pos = self.position

        # First child asteroid
        a1 = Asteroid(pos.x, pos.y, new_radius)
        a1.velocity = vel1 * 1.2  # make it faster

        # Second child asteroid
        a2 = Asteroid(pos.x, pos.y, new_radius)
        a2.velocity = vel2 * 1.2  # make it faster