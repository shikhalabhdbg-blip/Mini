import pygame
import sys
pygame.init()
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Mini Sprite Adventure")
BACKGROUND_COLOR = (30, 30, 30)
WHITE = (255, 255, 255)
RED = (255, 75, 75)
BLUE = (75, 75, 255)
GREEN = (75, 255, 75)
YELLOW = (255, 255, 75)
sprite_width = 60
sprite_height = 60
x = SCREEN_WIDTH // 2 - sprite_width // 2
y = SCREEN_HEIGHT // 2 - sprite_height // 2
speed = 7
current_color = WHITE
clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        x -= speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        x += speed
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        y -= speed
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        y += speed
    x = max(0, min(x, SCREEN_WIDTH - sprite_width))
    y = max(0, min(y, SCREEN_HEIGHT - sprite_height))
    if x == 0:
        current_color = RED
    elif x == SCREEN_WIDTH - sprite_width:
        current_color = BLUE
    elif y == 0:
        current_color = GREEN
    elif y == SCREEN_HEIGHT - sprite_height:
        current_color = YELLOW
    else:
        current_color = WHITE
    screen.fill(BACKGROUND_COLOR)
    sprite_rect = pygame.Rect(x, y, sprite_width, sprite_height)
    pygame.draw.rect(screen, current_color, sprite_rect)
    pygame.draw.rect(screen, WHITE, sprite_rect, 3)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
sys.exit()