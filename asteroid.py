from typing import override
import random

import pygame
from pygame.surface import Surface
import circleshape
import constants
from logger import log_event

class Asteroid(circleshape.CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)


    @override
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)


    @override
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()

        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        rand_angle = random.uniform(20, 50)

        #getting velocity for direction of new asteroids
        first_asteroid_velocity = self.velocity.rotate(rand_angle)
        second_asteroid_velocity = self.velocity.rotate(-rand_angle)

        new_radius = self.radius - constants.ASTEROID_MIN_RADIUS

        #creating two new asteroids
        asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)

        asteroid_1.velocity = first_asteroid_velocity * 1.2
        asteroid_2.velocity = second_asteroid_velocity * 1.2
