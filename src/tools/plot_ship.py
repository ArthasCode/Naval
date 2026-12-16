import numpy as np
import matplotlib.pyplot as plt

def plot_ship_and_return_artists(
		ship_coords: tuple = (0,0),
		shape: tuple = (10,10),
		vel: tuple = (2,2),
		*,
		save_fig_path: str = "" 
):
	"""
	A function to draw and plot a ship, with it's velocity vector,
	on a bidimensional grid.

	Keywords arguments:
	ship - the ship to be drawn
	shape - the shape of the grid
	vel - the velocity coordinates (with it's origin on the ship)
	save_fig_path - the path for saving the chart

	Returns: 
	fig - the Figure object (matplotlib)
	ax - the Axes object (matplotlib)
	scat - the object from ax.scatter method
	anno - the object from ax.annotate method
	"""
	
	fig, ax = plt.subplots(figsize=(7, 4.7))

	grid_shape = shape
	y_lim = grid_shape[1]
	x_lim = grid_shape[0]
	ax.set_ylim(0, y_lim)
	ax.set_xlim(0, x_lim)
	
	ax.set_aspect("equal")
	
	ax.set_title("naval grid")
	ax.set_xlabel("m")
	ax.set_ylabel("m")
	
	ax.grid(True)
	
	scat = ax.scatter(ship_coords[0], ship_coords[1], color='blue')
	
	vel_v = np.asarray(vel) # graduated in knot (or 1852 m/h = 0.514 m/s)
	
	anno = ax.annotate(
		"",
		xy=vel_v + ship_coords, # defining the ship as the origin
		xytext=ship_coords,
		arrowprops=dict(arrowstyle="->", color='green')
	)

	if save_fig_path:
		fig.savefig(save_fig_path)
	
	return fig, ax, scat, anno


def plot_ship(
		ship: tuple = (0,0),
		shape: tuple = (10,10),
		vel: tuple = (2,2),
		*,
		save_fig_path: str = "" 
	):
	"""
	A function to draw and plot a ship, with it's velocity vector,
	on a bidimensional grid.

	Keywords arguments:
	ship - the ship to be drawn
	shape - the shape of the grid
	vel - the velocity coordinates (with it's origin on the ship)
	save_fig_path - the path for saving the chart

	Returns: 
	fig - the Figure object (matplotlib)
	ax - the Axes object (matplotlib)
	"""
	
	fig, ax, _, _ = plot_ship_and_return_artists(ship, shape, vel, save_fig_path=save_fig_path)
	return fig, ax