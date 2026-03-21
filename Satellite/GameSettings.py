import pygame
import pygame_textinput
from Physics import distance_calculation, orbital_velocity, dt, earth_mass

SIZE_X = 1200
SIZE_Y = 800
DEFAULT_FRAME_RATE = 60

CENTER_EARTH_X = 600
CENTER_EARTH_Y = 400
EARTH_WIDTH = 60

CENTER_MOON_X = 900
CENTER_MOON_Y = 400
MOON_WIDTH = 10

INITIAL_CURR_X = 500
INITIAL_CURR_Y = 400
SATELLITE_RADIUS = 10

BACKGROUND_COLOR = (0, 0, 0)
EARTH_COLOR = (0, 0, 255)
MOON_COLOR = (128, 128, 128)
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
    dxSatellite = CENTER_EARTH_X - INITIAL_CURR_X
    dySatellite = CENTER_EARTH_Y - INITIAL_CURR_Y
    distanceSatelliteEarth = distance_calculation(dxSatellite, dySatellite)

    velocitySatellite = orbital_velocity(distanceSatelliteEarth, earth_mass)
    vxSatellite = -dySatellite / distanceSatelliteEarth * velocitySatellite
    vySatellite = dxSatellite / distanceSatelliteEarth * velocitySatellite

    dxMoon = CENTER_EARTH_X - CENTER_MOON_X
    dyMoon = CENTER_EARTH_Y - CENTER_MOON_Y
    distanceMoonEarth = distance_calculation(dxMoon, dyMoon)

    velocityMoon = orbital_velocity(distanceMoonEarth, earth_mass)
    vxMoon = -dyMoon / distanceMoonEarth * velocityMoon
    vyMoon = dxMoon / distanceMoonEarth * velocityMoon

    return {
        "curr_x_satellite": INITIAL_CURR_X,
        "curr_y_satellite": INITIAL_CURR_Y,
        "prev_x_satellite": INITIAL_CURR_X - vxSatellite * dt,
        "prev_y_satellite": INITIAL_CURR_Y - vySatellite * dt,
        "curr_x_moon": CENTER_MOON_X,
        "curr_y_moon": CENTER_MOON_Y,
        "prev_x_moon": CENTER_MOON_X - vxMoon * dt,
        "prev_y_moon": CENTER_MOON_Y - vyMoon * dt,
        "paused": False,
        "frame_rate": DEFAULT_FRAME_RATE,
    }