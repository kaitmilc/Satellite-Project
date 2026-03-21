import math
from VerletIntegration import verlet_integration
G = 0.1
earth_mass = 1000
moon_mass = 12
dt = 1/60
#FORCE_EARTH_ON_MOON = 

def distance_calculation(dx, dy):
    return math.sqrt(dx*dx + dy*dy)

def orbital_velocity(distance, M):
    return math.sqrt(G * M / distance)

def accerelation_change(change, distance, force):
    return (change / distance) * force

def force_calculation(distance, M):
    return G * M / (distance * distance)

def orbit_calculation(currX, currY, prevX, prevY, CenterEarthX, CenterEarthY):
    dx = CenterEarthX - currX
    dy = CenterEarthY - currY
    distance = distance_calculation(dx, dy)

    force = force_calculation(distance, earth_mass)

    ax = accerelation_change(dx, distance, force)
    ay = accerelation_change(dy, distance, force)

    return (verlet_integration(currX, prevX, ax, dt)), (verlet_integration(currY, prevY, ay, dt))



def satellite_orbit_calculation(currX, currY, prevX, prevY, CenterEarthX, CenterEarthY, CenterMoonX, CenterMoonY):
    dxEarth = CenterEarthX - currX
    dyEarth = CenterEarthY - currY
    distanceEarth = distance_calculation(dxEarth, dyEarth)

    forceEarth = force_calculation(distanceEarth, earth_mass)

    dxMoon = CenterMoonX - currX
    dyMoon = CenterMoonY - currY
    distanceMoon = distance_calculation(dxMoon, dyMoon)

    forceMoon = force_calculation(distanceMoon, moon_mass)

    ax = accerelation_change(dxEarth, distanceEarth, forceEarth) + accerelation_change(dxMoon, distanceMoon, forceMoon)
    ay = accerelation_change(dyEarth, distanceEarth, forceEarth) + accerelation_change(dyMoon, distanceMoon, forceMoon)

    return (verlet_integration(currX, prevX, ax, dt)), (verlet_integration(currY, prevY, ay, dt))

    
   
