import sys
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")

    clock = pygame.time.Clock()
    dt = 0

    # === Groups ===
    updatable = pygame.sprite.Group()  # must be named "updatable"
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()  # must be named "asteroids"
    shots = pygame.sprite.Group()      # must be named "shots"

    # === Containers (must be set BEFORE instances are created) ===
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Player.containers = (updatable, drawable)
    # We will NOT rely on Shot.containers anymore
    # Shot.containers = (shots, updatable, drawable)

    # === Instances ===
    field = AsteroidField()
    # pass groups into the player so it can add shots explicitly
    player = Player(
        SCREEN_WIDTH / 2,
        SCREEN_HEIGHT / 2,
        shots,
        updatable,
        drawable,
    )

    # === Game loop ===
    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Update all updatables (player, field, asteroids, shots)
        updatable.update(dt)

        # Collision checks
        for asteroid in asteroids:
            # Player vs asteroid
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            # Shots vs asteroid (note: INSIDE asteroid loop)
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()  # split instead of kill
                    shot.kill()       # shot still dies
                    break  # stop checking more shots for this asteroid

        # Draw all drawables
        screen.fill("black")
        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()

        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
