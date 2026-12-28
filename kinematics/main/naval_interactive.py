import matplotlib.pyplot as plt
import numpy as np

from naval.tools.kinematics.naval_interactive import NavalScene
from naval.tools.kinematics.ship import Ship

vel_v = np.asarray([2,1])
ship_coords = np.asarray([1,1])
ship = Ship(coords=ship_coords, vel=vel_v)

n = NavalScene(ship)

plt.show()