def draw_fig():
    fig, ax = plt.subplots()


    ax.set_title("Ship Dynamics")
    ax.set_ylim(y_min, y_max)
    ax.set_xlim(x_min, x_max)
    ax.set_xlabel('m')
    ax.set_ylabel('m')
    ax.set_aspect("equal", adjustable="box")
    ax.grid(True)
    
    scat = plt.scatter(s0[0], s0[1], color='blue')
    ann_v = plt.annotate(
        text='',
        xytext=s0,
        xy=s0 + v0,
        arrowprops=dict(arrowstyle="->", color='green')
    )
    
    ann_F = plt.annotate(
        text='',
        xytext=s0,
        xy=s0 + F,
        arrowprops=dict(arrowstyle="->", color='orange')
    )

    return fig, ax, scat, ann_v, ann_F