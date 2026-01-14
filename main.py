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

x = 100  # volume total en cm3

grosse = Patate(x)
m1 = grosse.masse_peel() 

pourcent_en_plus = []
values = []

for i in range(1, 100):
    petite = Patate(x/i)
    mi = petite.masse_peel() * i 
    percent = (mi / m1 - 1) * 100
    values.append(i)
    pourcent_en_plus.append(percent)

plt.title("Patate Graph")
plt.plot(values, pourcent_en_plus)

plt.xlabel("Nombre de morceaux (i)")
plt.ylabel("% d'épluchure en plus")
plt.grid(True)
plt.show()