import pygame
from Physics import orbit_calculation, satellite_orbit_calculation
from GameSettings import (
    SIZE_X,
    SIZE_Y,
    CENTER_EARTH_X,
    CENTER_EARTH_Y,
    SATELLITE_RADIUS,
    BACKGROUND_COLOR,
    EARTH_COLOR,
    MOON_WIDTH,
    EARTH_WIDTH,
    CENTER_MOON_X,
    CENTER_MOON_Y,
    MOON_COLOR,
    SATELLITE_COLOR,
    BUTTON_RECT,
    BUTTON_COLOR,
    INPUT_RECT,
    INPUT_BG_COLOR,
    INPUT_BORDER_COLOR,
    create_text_input,
    create_initial_state,
)

SUBSTEPS = 5  # try 5-20

def main():
    screen = pygame.display.set_mode((SIZE_X, SIZE_Y))
    textinput = create_text_input()
    state = create_initial_state()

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
                        state["frame_rate"] = float(textinput.value) * 60
                    except ValueError:
                        print("Invalid input")

            if event.type == pygame.MOUSEBUTTONDOWN:
                if BUTTON_RECT.collidepoint(event.pos):
                    state["paused"] = not state["paused"]

        screen.fill(BACKGROUND_COLOR)

        # Draw planet
        pygame.draw.circle(screen, EARTH_COLOR, (CENTER_EARTH_X, CENTER_EARTH_Y), EARTH_WIDTH)
        if not state["paused"]:
            for _ in range(SUBSTEPS):
                next_x_satellite, next_y_satellite = satellite_orbit_calculation(
                    state["curr_x_satellite"],
                    state["curr_y_satellite"],
                    state["prev_x_satellite"],
                    state["prev_y_satellite"],
                    CENTER_EARTH_X,
                    CENTER_EARTH_Y,
                    state["curr_x_moon"],
                    state["curr_y_moon"],
                )

                state["prev_x_satellite"] = state["curr_x_satellite"]
                state["prev_y_satellite"] = state["curr_y_satellite"]
                state["curr_x_satellite"] = next_x_satellite
                state["curr_y_satellite"] = next_y_satellite

                next_x_moon, next_y_moon = orbit_calculation(
                    state["curr_x_moon"],
                    state["curr_y_moon"],
                    state["prev_x_moon"],
                    state["prev_y_moon"],
                    CENTER_EARTH_X,
                    CENTER_EARTH_Y,
                )

                state["prev_x_moon"] = state["curr_x_moon"]
                state["prev_y_moon"] = state["curr_y_moon"]
                state["curr_x_moon"] = next_x_moon
                state["curr_y_moon"] = next_y_moon
        # Draw satellite
        pygame.draw.circle(
            screen,
            SATELLITE_COLOR,
            (int(state["curr_x_satellite"]), int(state["curr_y_satellite"])),
            SATELLITE_RADIUS,
        )

        pygame.draw.circle(
            screen, 
            MOON_COLOR, 
            (int(state["curr_x_moon"]), int(state["curr_y_moon"])), 
            MOON_WIDTH
            )


        pygame.draw.rect(screen, INPUT_BG_COLOR, INPUT_RECT)
        pygame.draw.rect(screen, INPUT_BORDER_COLOR, INPUT_RECT, 2)
        screen.blit(textinput.surface, (INPUT_RECT.x + 5, INPUT_RECT.y + 5))

        pygame.draw.rect(screen, BUTTON_COLOR, BUTTON_RECT)

        if state["paused"]:
            pygame.draw.polygon(screen, (0, 0, 0), [
                (BUTTON_RECT.x + 20, BUTTON_RECT.y + 10),
                (BUTTON_RECT.x + 20, BUTTON_RECT.y + 40),
                (BUTTON_RECT.x + 60, BUTTON_RECT.y + 25)
            ])
        else:
            pygame.draw.rect(screen, (0, 0, 0), (BUTTON_RECT.x + 15, BUTTON_RECT.y + 10, 10, 30))
            pygame.draw.rect(screen, (0, 0, 0), (BUTTON_RECT.x + 45, BUTTON_RECT.y + 10, 10, 30))

        pygame.display.update()
        clock.tick(state["frame_rate"])

if __name__ == '__main__':
    pygame.init()
    main()
    pygame.quit()