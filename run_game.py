import pygame
import random

# Initialize Pygame
pygame.init()

# Game Constants
WIDTH, HEIGHT = 1400, 700
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
PLAYER_SPEED = 30
OBSTACLE_SPEED = 10

FONT = pygame.font.Font(None, 36)

# Load assets
# Use forward slashes for better cross-platform compatibility
player_img = pygame.image.load("c:/Users/muska/OneDrive/Pictures/CUTE GIRL.png")
obstacle_img = pygame.image.load("c:/Users/muska/OneDrive/Pictures/OBSTACLE.jpg")
bg_img = pygame.image.load("c:/Users/muska/OneDrive/Pictures/BACKGROUND.jpg")

# Scale images once, before the game loop
player_img = pygame.transform.scale(player_img, (90, 90))
obstacle_img = pygame.transform.scale(obstacle_img, (100, 100))
bg_img = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))

# Create Game Window
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("RUN RUN RUN ")

# Player Setup
player = pygame.Rect(WIDTH//5 - 25, HEIGHT - 100, 70, 70)

# Obstacles
obstacles = []
for _ in range(5):
    x_pos = random.randint(100, WIDTH - 100)
    y_pos = random.randint(-600, -50)
    obstacles.append(pygame.Rect(x_pos, y_pos, 50, 50))

# Game Variables
clock = pygame.time.Clock()
running = True
score = 0
bg_y = 0  # Background position for scrolling

# Game Loop
while running:
    screen.fill(WHITE)

    # Scroll Background
    screen.blit(bg_img, (0, bg_y))
    screen.blit(bg_img, (0, bg_y - HEIGHT))
    bg_y += 10
    if bg_y >= HEIGHT:
        bg_y = 0  

    # Handle Eve nts
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.x > 100:
        player.x -= PLAYER_SPEED
    if keys[pygame.K_RIGHT] and player.x < WIDTH - 150:
        player.x += PLAYER_SPEED

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move Obstacles
    for obs in obstacles:
        obs.y += OBSTACLE_SPEED
        if obs.y > HEIGHT:
            obs.y = random.randint(-600, -50)
            obs.x = random.randint(100, WIDTH - 100)
            score += 1 

    # Draw Player & Obstacles
    screen.blit(player_img, (player.x, player.y))
    for obs in obstacles:
        screen.blit(obstacle_img, (obs.x, obs.y))

    # Collision Detection
    for obs in obstacles:
        if player.colliderect(obs):
            print("Game Over !!!!! YOUR LAST SCORE WAS  :",score)
            running = False

    # Display Score
    score_text = FONT.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    # Update Display
    pygame.display.flip()
    clock.tick(50)

pygame.quit()
