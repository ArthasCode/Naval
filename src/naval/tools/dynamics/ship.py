from dataclasses import dataclass
import numpy as np

@dataclass
class Ship:
    """
    A class for the ship's management, as it's movement and attributes
    """
    coords: np.ndarray = (1,1)
    mass: float = 50
    vel: np.ndarray = (2,2)
    force: np.ndarray = (1,1)
    _M_PER_S_PER_KNOT = (1852 / 3600)
    
    def move(self, dt: float) -> None:
        # self.vel_0 = np.asarray() # in knot
        vel_m_per_s = self.vel * self._M_PER_S_PER_KNOT
        self.coords = self.coords + vel_m_per_s * dt
        
        a = self.force / self.mass
        self.vel = self.vel + a * dt

    def get_coords(self) -> np.ndarray:
        return self.coords
    
    
    def get_vel(self) -> np.ndarray:
        return self.vel

    
    def set_vel(self, vel: tuple | list | np.ndarray):
        self.vel = np.asarray(vel)


    def set_coords(self, coords: tuple | list | np.ndarray):
        self.coords = np.asarray(coords)