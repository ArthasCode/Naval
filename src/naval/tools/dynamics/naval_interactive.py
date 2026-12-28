from matplotlib.widgets import Slider, Button
import matplotlib.pyplot as plt
import numpy as np

from naval.tools.dynamics.ship import Ship
from naval.tools.dynamics.draw_grid import draw_fig
class NavalScene:
    def __init__(self,
                 ship: Ship,
                 interval = 100,
                 *,
                 shape = (10,10)):
        self.ship = ship
        
        self._init_ship_coords = self.ship.get_coords()
        
        force = self.ship.get_F()
        self._init_force = force
        
        force_x_init = force[0]
        force_y_init = force[1]
        
        vel = self.ship.get_vel()
        self.fig, self.ax, self.scat, self.ann_v, self.ann_F = draw_fig(
					ship_coords=self._init_ship_coords, 
					v0=vel,
                    F=force,
				)
        
        self.interval = interval
        
        self.fig.subplots_adjust(bottom=0.3)
        
        ax_x = self.fig.add_axes((0.25, 0.1, 0.65, 0.03))
        ax_y = self.fig.add_axes((0.1, 0.25, 0.1, 0.65))
        
        self.force_x = Slider(
			ax=ax_x,
			label="force x",
			valmin=0,
			valinit=force_x_init,
			valmax=5,
		)
		
        self.force_y = Slider(
			ax=ax_y,
			label="force y",
			valmin=0,
			valmax=5,
			valinit=force_y_init,
			orientation="vertical"
		)
		