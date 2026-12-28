import numpy as np
import matplotlib.pyplot as plt

from matplotlib.widgets import Slider, Button
from tools.plot_ship import plot_ship_and_return_artists
from tools.ship import Ship

class NavalScene:
	
	def __init__(self,
              ship: Ship,
              interval = 100,
              *,
              vel_x_init: float = 0.5,
              vel_y_init: float = 0.5,
              shape :tuple = (10,10)):
		self.ship = ship
		self._init_ship_coords = self.ship.get_coords()
		vel = np.array([vel_x_init, vel_y_init])
		self.ship.set_vel(vel=vel)
		self._init_vel = self.ship.get_vel()
		self.interval = interval

		self.fig, self.ax, self.scat, self.ann = plot_ship_and_return_artists(
					ship_coords=self._init_ship_coords, 
					shape=shape,
					vel=(vel_x_init, vel_y_init)
				)

		self.fig.subplots_adjust(bottom=0.3)
  
		ax_x = self.fig.add_axes((0.25, 0.1, 0.65, 0.03))
		ax_y = self.fig.add_axes((0.1, 0.25, 0.1, 0.65))
		
		self.vel_x = Slider(
			ax=ax_x,
			label="velocity x",
			valmin=0,
			valinit=vel_x_init,
			valmax=5,
		)
		
		self.vel_y = Slider(
			ax=ax_y,
			label="velocity y",
			valmin=0,
			valmax=5,
			valinit=vel_y_init,
			orientation="vertical"
		)
  
		
		self.timer = self.fig.canvas.new_timer(interval=interval)
		self.timer.add_callback(self.render_ship_movement)

		self.vel_x.on_changed(self.adjust_vel)
		self.vel_y.on_changed(self.adjust_vel)

		axstart = self.fig.add_axes((0.8, 0.15, 0.1, 0.1))
		axstop = self.fig.add_axes((0.7, 0.15, 0.1, 0.1))
		axreset = self.fig.add_axes((0.6, 0.15, 0.1, 0.1))
		
		self.bstart = Button(axstart, label="Start")
		self.bstop = Button(axstop, label="Stop")
		self.breset = Button(axreset, label="Reset")
		
		self.bstart.on_clicked(self.start)
		self.bstop.on_clicked(self.stop)
		self.breset.on_clicked(self.reset)

	
	def _draw_artists_now(self):
		vel = self.ship.get_vel()
		ship_coords = self.ship.get_coords()
		self._draw_artists(ship_coords=ship_coords, vel=vel)
  
		
	def _draw_artists_to_begin(self):
		ship_coords = self._init_ship_coords
		self.ship.set_coords(coords=ship_coords)
  
		vel = self._init_vel
		self.ship.set_vel(vel=vel)
		self.vel_x.reset()
		self.vel_y.reset()
  
		self._draw_artists(ship_coords=ship_coords, vel=vel)

  
	def _draw_artists(self, ship_coords, vel):
		self.scat.set_offsets(ship_coords)
		self.ann.xy = ship_coords + vel
		self.ann.set_position(ship_coords)

		self.fig.canvas.draw_idle()

     
	def render_ship_movement(self, val=None):
		dt = self.interval / 1000 # convert to seconds
		vel_x = self.vel_x.val
		vel_y = self.vel_y.val
		self.ship.move(dt=dt, vel_x=vel_x, vel_y=vel_y)
  
		self._draw_artists_now()

	def adjust_vel(self, val=None):
		vel = np.array([self.vel_x.val, self.vel_y.val])
		self.ship.set_vel(vel=vel)
		self._draw_artists_now()
	
	def start(self, event):
		self.timer.start()
	
	def stop(self, event):
		self.timer.stop()
	
	def reset(self, event):
		self._draw_artists_to_begin()
		self.timer.stop()
		