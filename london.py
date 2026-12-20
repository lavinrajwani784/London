import pygame
import random
import math
import sys

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("London Explorer - Pygame Project")
clock = pygame.time.Clock()

# Colors
SKY_BLUE = (135, 175, 210)
THAMES_BLUE = (45, 95, 135)
ROAD_GRAY = (60, 60, 65)
BUS_RED = (210, 25, 30)
GOLD = (218, 165, 32)
STONE = (195, 180, 150)
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
RAIN_COLOR = (190, 220, 250)

# Fonts
font = pygame.font.SysFont("Arial", 24, bold=True)
small_font = pygame.font.SysFont("Arial", 18)

# Bus properties
bus_x = 100
bus_y = 435
bus_speed = 6
bus_width, bus_height = 130, 75

# Raindrops
raindrops = [[random.randint(0, WIDTH), random.randint(0, HEIGHT)] for _ in range(80)]

# Tea cup collectibles
tea_x = random.randint(200, WIDTH - 50)
tea_y = 465
score = 0
wheel_angle = 0

def draw_london_eye(x, y, radius, angle):
    # Support legs
    pygame.draw.line(screen, (100, 100, 110), (x, y), (x - 45, y + 110), 5)
    pygame.draw.line(screen, (100, 100, 110), (x, y), (x + 45, y + 110), 5)
    # Outer rim
    pygame.draw.circle(screen, WHITE, (x, y), radius, 3)
    pygame.draw.circle(screen, WHITE, (x, y), radius - 10, 2)
    # Spokes and capsules
    for i in range(12):
        theta = math.radians(i * 30 + angle)
        end_x = x + int(radius * math.cos(theta))
        end_y = y + int(radius * math.sin(theta))
        pygame.draw.line(screen, WHITE, (x, y), (end_x, end_y), 1)
        pygame.draw.circle(screen, (220, 235, 255), (end_x, end_y), 5)

def draw_big_ben(x, y):
    # Main tower
    pygame.draw.rect(screen, STONE, (x, y, 65, 260))
    # Clock section
    pygame.draw.rect(screen, GOLD, (x - 4, y - 35, 73, 45))
    pygame.draw.circle(screen, WHITE, (x + 32, y - 12), 18)
    pygame.draw.circle(screen, BLACK, (x + 32, y - 12), 18, 2)
    # Clock hands
    pygame.draw.line(screen, BLACK, (x + 32, y - 12), (x + 32, y - 24), 2)
    pygame.draw.line(screen, BLACK, (x + 32, y - 12), (x + 42, y - 12), 2)
    # Spire
    pygame.draw.polygon(screen, (70, 80, 90), [(x - 4, y - 35), (x + 69, y - 35), (x + 32, y - 110)])

def draw_double_decker_bus(x, y):
    # Main red body
    pygame.draw.rect(screen, BUS_RED, (x, y, bus_width, bus_height), border_radius=8)
    # Top deck windows
    for i in range(4):
        pygame.draw.rect(screen, (200, 235, 255), (x + 12 + i * 28, y + 10, 22, 18), border_radius=3)
    # Bottom deck windows
    for i in range(3):
        pygame.draw.rect(screen, (200, 235, 255), (x + 12 + i * 28, y + 40, 22, 18), border_radius=3)
    # Rear open platform
    pygame.draw.rect(screen, BLACK, (x + 102, y + 38, 20, 32))
    # Wheels
    pygame.draw.circle(screen, BLACK, (x + 30, y + bus_height), 14)
    pygame.draw.circle(screen, (180, 180, 180), (x + 30, y + bus_height), 6)
    pygame.draw.circle(screen, BLACK, (x + 100, y + bus_height), 14)
    pygame.draw.circle(screen, (180, 180, 180), (x + 100, y + bus_height), 6)

# Main Game Loop
running = True
while running:
    screen.fill(SKY_BLUE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and bus_x > 0:
        bus_x -= bus_speed
    if keys[pygame.K_RIGHT] and bus_x < WIDTH - bus_width:
        bus_x += bus_speed

    # Background Scenery
    wheel_angle += 0.3
    draw_london_eye(680, 260, 115, wheel_angle)
    draw_big_ben(140, 180)

    # River Thames & Road
    pygame.draw.rect(screen, THAMES_BLUE, (0, 400, WIDTH, 40))
    pygame.draw.rect(screen, ROAD_GRAY, (0, 440, WIDTH, 160))
    # Road markings
    for i in range(0, WIDTH, 60):
        pygame.draw.rect(screen, WHITE, (i, 515, 35, 6))

    # Draw Tea Cup Collectible
    pygame.draw.rect(screen, WHITE, (tea_x, tea_y, 24, 20), border_bottom_left_radius=8, border_bottom_right_radius=8)
    pygame.draw.arc(screen, WHITE, (tea_x + 18, tea_y + 3, 10, 12), -1.5, 1.5, 3)

    # Collision with Tea Cup
    bus_rect = pygame.Rect(bus_x, bus_y, bus_width, bus_height)
    tea_rect = pygame.Rect(tea_x, tea_y, 24, 20)
    if bus_rect.colliderect(tea_rect):
        score += 1
        tea_x = random.randint(40, WIDTH - 60)

    # Draw Bus
    draw_double_decker_bus(bus_x, bus_y)

    # Draw & Update London Rain
    for drop in raindrops:
        pygame.draw.line(screen, RAIN_COLOR, (drop[0], drop[1]), (drop[0] - 2, drop[1] + 10), 2)
        drop[1] += 7
        drop[0] -= 1
        if drop[1] > HEIGHT:
            drop[1] = random.randint(-20, -5)
            drop[0] = random.randint(0, WIDTH)

    # UI Text
    score_text = font.render(f"British Tea Collected: {score}", True, WHITE)
    controls_text = small_font.render("Use LEFT and RIGHT arrow keys to drive the bus!", True, WHITE)
    screen.blit(score_text, (20, 20))
    screen.blit(controls_text, (20, 50))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
