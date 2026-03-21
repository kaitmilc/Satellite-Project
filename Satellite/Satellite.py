import pygame
import math
import pygame_textinput
from VerletIntegration import verlet_integration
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
CenterEarthX = 600
CenterEarthY = 400
currX = 500
currY = 400
prevX = 499
prevY = 399
SateliteR = 10

textinput = pygame_textinput.TextInputVisualizer(
    font_object=pygame.font.SysFont("Consolas", 36),
    cursor_blink_interval=400, # Blinking interval in ms
)

# Physics constants
G = 0.1       # gravitational constant (tweak for faster/slower sim)
M = 1000      # mass of planet
dt = 30/60    # time step, larger = faster simulation

dx = CenterEarthX - currX
dy = CenterEarthY - currY
distance = math.sqrt(dx*dx + dy*dy)

# orbital speed
v = math.sqrt(G * M / distance)

# perpendicular direction
vx = -dy / distance * v
vy = dx / distance * v

# encode velocity into previous position
prevX = currX - vx * dt
prevY = currY - vy * dt


clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))

    # Draw planet
    pygame.draw.circle(screen, (0, 0, 255), (CenterEarthX, CenterEarthY), 60)

    # Calculate distance from center of earth
    dx = CenterEarthX - currX
    dy = CenterEarthY - currY
    distance = math.sqrt(dx*dx + dy*dy)

    # Find gravitational Force
    force = G * M / (distance * distance)

    # Calculate acceleration 
    ax = (dx / distance) * force
    ay = (dy / distance) * force
    
    # Compute next position
    x = verlet_integration(currX, prevX, ax, dt)
    y = verlet_integration(currY, prevY, ay, dt)

    # Update positioning
    prevX = currX
    prevY = currY
    currX = x
    currY = y

    # Draw satellite
    pygame.draw.circle(screen, (255, 0, 0), (int(x), int(y)), SateliteR)

    pygame.display.update()
    clock.tick(60)

pygame.quit()