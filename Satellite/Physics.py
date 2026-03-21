import math
from VerletIntegration import verlet_integration
G = 0.1
M = 1000
dt = 1

def distance_calculation(dx, dy):
    return math.sqrt(dx*dx + dy*dy)

def orbital_velocity(distance):
    return math.sqrt(G * M / distance)

def accerelation_change(change, distance, force):
    return (change / distance) * force

def force_calculation(distance):
    return G * M / (distance * distance)

def orbit_calculation(currX, currY, prevX, prevY, CenterEarthX, CenterEarthY):
    dx = CenterEarthX - currX
    dy = CenterEarthY - currY
    distance = distance_calculation(dx, dy)

    force = force_calculation(distance)

    ax = accerelation_change(dx, distance, force)
    ay = accerelation_change(dy, distance, force)

    return (verlet_integration(currX, prevX, ax, dt)), (verlet_integration(currY, prevY, ay, dt))

    
