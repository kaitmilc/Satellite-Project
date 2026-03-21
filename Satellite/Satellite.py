import pygame
import math
import pygame_textinput
from VerletIntegration import verlet_integration

def main():
    size_x = 1200
    size_y = 800
    screen = pygame.display.set_mode((size_x, size_y))
    framesRate = 60

    # Planet and satellite setup
    CenterEarthX = 600
    CenterEarthY = 400
    currX = 500
    currY = 400
    prevX = 499
    prevY = 399
    SateliteR = 10

    paused = False

    button_rect = pygame.Rect(1050, 50, 80, 50)

    # Text input setup
    textinput = pygame_textinput.TextInputVisualizer(
        font_object=pygame.font.SysFont("Consolas", 36),
        cursor_blink_interval=400,
    )

    # Physics constants
    G = 0.1
    M = 1000
    dt = 1

    # Initial velocity setup
    dx = CenterEarthX - currX
    dy = CenterEarthY - currY
    distance = math.sqrt(dx*dx + dy*dy)

    v = math.sqrt(G * M / distance)

    vx = -dy / distance * v
    vy = dx / distance * v

    prevX = currX - vx * dt
    prevY = currY - vy * dt

    clock = pygame.time.Clock()
    running = True

    while running:
        events = pygame.event.get()

        textinput.update(events)

        for event in events:
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    print("User entered:", textinput.value)
                    try:
                        framesRate = float(textinput.value) * 60
                    except:
                        print("Invalid input")

            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    paused = not paused

        screen.fill((0, 0, 0))

        # Draw planet
        pygame.draw.circle(screen, (0, 0, 255), (CenterEarthX, CenterEarthY), 60)

        if not paused:
            dx = CenterEarthX - currX
            dy = CenterEarthY - currY
            distance = math.sqrt(dx*dx + dy*dy)

            force = G * M / (distance * distance)

            ax = (dx / distance) * force
            ay = (dy / distance) * force

            x = verlet_integration(currX, prevX, ax, dt)
            y = verlet_integration(currY, prevY, ay, dt)

            prevX = currX
            prevY = currY
            currX = x
            currY = y

        # Draw satellite
        pygame.draw.circle(screen, (255, 0, 0), (int(currX), int(currY)), SateliteR)

        input_rect = pygame.Rect(50, 50, 50, 50)
        pygame.draw.rect(screen, (255, 255, 255), input_rect)
        pygame.draw.rect(screen, (0, 0, 0), input_rect, 2)
        screen.blit(textinput.surface, (input_rect.x + 5, input_rect.y + 5))

        pygame.draw.rect(screen, (200, 200, 200), button_rect)

        if paused:
            pygame.draw.polygon(screen, (0, 0, 0), [
                (button_rect.x + 20, button_rect.y + 10),
                (button_rect.x + 20, button_rect.y + 40),
                (button_rect.x + 60, button_rect.y + 25)
            ])
        else:
            pygame.draw.rect(screen, (0, 0, 0), (button_rect.x + 15, button_rect.y + 10, 10, 30))
            pygame.draw.rect(screen, (0, 0, 0), (button_rect.x + 45, button_rect.y + 10, 10, 30))

        pygame.display.update()
        clock.tick(framesRate)

if __name__ == '__main__':
    pygame.init()
    main()
    pygame.quit()