import math

def color_distance(color1, color2):

    r1, g1, b1 = color1
    r2, g2, b2 = color2
    return math.sqrt((r1 - r2) ** 2 + (g1 - g2) ** 2 + (b1 - b2) ** 2)

def percentage_(color_distance):
    return round (100 - ((color_distance/442)*100))
