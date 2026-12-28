import matplotlib.pyplot as plt

def draw_fig(ship_coords, v0, F, x_min = 0, x_max = 10, y_min = 0, y_max = 10):
    fig, ax = plt.subplots()


    ax.set_title("Ship Dynamics")
    ax.set_ylim(y_min, y_max)
    ax.set_xlim(x_min, x_max)
    ax.set_xlabel('m')
    ax.set_ylabel('m')
    ax.set_aspect("equal", adjustable="box")
    ax.grid(True)
    
    scat = plt.scatter(ship_coords[0], ship_coords[1], color='blue')
    ann_v = plt.annotate(
        text='',
        xytext=ship_coords,
        xy=ship_coords + v0,
        arrowprops=dict(arrowstyle="->", color='green')
    )
    
    ann_F = plt.annotate(
        text='',
        xytext=ship_coords,
        xy=ship_coords + F,
        arrowprops=dict(arrowstyle="->", color='orange')
    )

    return fig, ax, scat, ann_v, ann_F