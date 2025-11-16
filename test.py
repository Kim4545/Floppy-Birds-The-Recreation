import pygame
from sys import exit

# Constants
X_SCREEN, Y_SCREEN = 1080, 720
FPS = 60
OBJECT_SPEED = 5
OBSTACLE_WIDTH, OBSTACLE_HEIGHT = 50, 300

# Initial position
moving_ob = X_SCREEN

# Pygame setup
pygame.init()
SCREEN = pygame.display.set_mode((X_SCREEN, Y_SCREEN))
pygame.display.set_caption("Obstacle Test")
clock = pygame.time.Clock()

# Obstacle surface
obstacle_surface = pygame.Surface((OBSTACLE_WIDTH, OBSTACLE_HEIGHT))
obstacle_surface.fill((0, 255, 0))

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    # Update position
    moving_ob -= OBJECT_SPEED
    if moving_ob + OBSTACLE_WIDTH < 0:
        moving_ob = X_SCREEN

    # Draw
    SCREEN.fill((0, 0, 0))  # Clear screen
    SCREEN.blit(obstacle_surface, (moving_ob, Y_SCREEN - OBSTACLE_HEIGHT))  # Draw at bottom
    pygame.display.update()
    clock.tick(FPS)