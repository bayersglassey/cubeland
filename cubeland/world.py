import numpy as np
from random import random


class CubeWorld:

    def __init__(self, shape=(256, 256, 256, 3)):
        self.shape = shape
        self.cubes = np.zeros(shape)

    def clear(self):
        self.cubes[:] = 0

    def draw_ground(self):
        cubes = self.cubes

        # Fill in the ground
        h = self.shape[2] // 2
        cubes[:,:,h] = (30, 200, 30)
        for y in range(0, h - 1):
            cubes[:,:,y] = (230, 80, 30)

    def draw_cube(self, point, w=5, value=0):
        cubes = self.cubes
        cubes[*(slice(x - w, x + w) for x in point)] = value
