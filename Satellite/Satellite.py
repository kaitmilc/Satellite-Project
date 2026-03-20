import pygame
import math
pygame.init()

# Screen setup
size_x = 1200
size_y = 800
screen = pygame.display.set_mode((size_x, size_y))

# Colors & font
colour = (0, 255, 255)
font = pygame.font.Font(None, 36)
location = (300, 10)

# Planet and satellite setup
CenterEarthX = 400
CenterEarthY = 300
x = 500
y = 400
SateliteR = 10

# Physics constants
G = 0.1       # gravitational constant (tweak for faster/slower sim)
M = 1000      # mass of planet
dt = 30/60    # time step, larger = faster simulation

# Compute initial distance and direction
dx = CenterEarthX - x
dy = CenterEarthY - y
distance = math.sqrt(dx*dx + dy*dy)

# Orbital speed (circular orbit)
speed = math.sqrt(G * M / distance)

# Tangential direction (perpendicular to radius vector)
vx = -dy
vy = dx
mag = math.sqrt(vx*vx + vy*vy)
vx /= mag
vy /= mag

# Apply orbital speed
vx *= speed
vy *= speed

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))

    # Draw planet
    pygame.draw.circle(screen, (0, 0, 255), (CenterEarthX, CenterEarthY), 60)

    # Compute distance vector to planet
    dx = CenterEarthX - x
    dy = CenterEarthY - y
    distance = math.sqrt(dx*dx + dy*dy)

    # Normalize direction
    dx /= distance
    dy /= distance

    # Gravitational acceleration
    force = G * M / (distance * distance)
    ax = dx * force
    ay = dy * force

    # Update velocity and position
    vx += ax * dt
    vy += ay * dt
    x += vx * dt
    y += vy * dt

    # Draw satellite
    pygame.draw.circle(screen, (255, 0, 0), (int(x), int(y)), SateliteR)

    pygame.display.update()
    clock.tick(60)

pygame.quit()