from typing import override

import pygame
from pygame.surface import Surface
import circleshape
import constants

class Asteroid(circleshape.CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)


    @override
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)


    @override
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
