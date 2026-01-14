import math
import matplotlib.pyplot as plt

def root(n, p):
    return n ** (1/p)

class Patate:
    def __init__(self, volume):
        self.volume = volume  # cm3
    
    def get_radius_from_volume(self):
        radius = root((3 * self.volume) / (4 * math.pi), 3)
        return radius
    
    def surface(self):
        r = self.get_radius_from_volume()
        return 4 * math.pi * r**2  # cm2
    
    def volume_peel(self, thickness=0.02):
        return self.surface() * thickness  # cm3
    
    def masse_peel(self, thickness=0.02):
        return self.volume_peel(thickness) * 1.10  # g

x = 1000  # volume in cm3

grosse = Patate(x)
petite = Patate(x/2)

m1 = grosse.masse_peel()
m2 = petite.masse_peel()*2

print(f"peau 1 grosse patate {m1}, peau 2 petites {m2}, ratio {m2/m1}")