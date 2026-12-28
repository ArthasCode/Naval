import matplotlib.pyplot as plt
import numpy as np

from tools.naval_interactive import NavalScene
from tools.ship import Ship

vel_v = np.asarray([2,1])
ship_coords = np.asarray([1,1])
ship = Ship(coords=ship_coords, vel=vel_v)

n = NavalScene(ship)

plt.show()