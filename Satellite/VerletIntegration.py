
def verlet_integration(curX, prevX, acc, timeDif):
    return ((2*curX) - prevX + (acc * timeDif * timeDif))