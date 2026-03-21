import pygame
import pygame_textinput
from Physics import distance_calculation, orbital_velocity, dt

SIZE_X = 1200
SIZE_Y = 800
DEFAULT_FRAME_RATE = 60

CENTER_EARTH_X = 600
CENTER_EARTH_Y = 400

INITIAL_CURR_X = 500
INITIAL_CURR_Y = 400
SATELLITE_RADIUS = 10

BACKGROUND_COLOR = (0, 0, 0)
PLANET_COLOR = (0, 0, 255)
SATELLITE_COLOR = (255, 0, 0)

BUTTON_RECT = pygame.Rect(1050, 50, 80, 50)
BUTTON_COLOR = (200, 200, 200)

INPUT_RECT = pygame.Rect(50, 50, 50, 50)
INPUT_BG_COLOR = (255, 255, 255)
INPUT_BORDER_COLOR = (0, 0, 0)


def create_text_input():
    return pygame_textinput.TextInputVisualizer(
        font_object=pygame.font.SysFont("Consolas", 36),
        cursor_blink_interval=400,
    )


def create_initial_state():
    dx = CENTER_EARTH_X - INITIAL_CURR_X
    dy = CENTER_EARTH_Y - INITIAL_CURR_Y
    distance = distance_calculation(dx, dy)

    velocity = orbital_velocity(distance)
    vx = -dy / distance * velocity
    vy = dx / distance * velocity

    return {
        "curr_x": INITIAL_CURR_X,
        "curr_y": INITIAL_CURR_Y,
        "prev_x": INITIAL_CURR_X - vx * dt,
        "prev_y": INITIAL_CURR_Y - vy * dt,
        "paused": False,
        "frame_rate": DEFAULT_FRAME_RATE,
    }