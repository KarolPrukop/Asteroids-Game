import pygame
import random

from circleshape import CircleShape
from constants import *
from logger import log_event, log_state

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            new_direction = random.uniform(20,50)
            directio_one = self.velocity.rotate(new_direction)
            directio_two = self.velocity.rotate(-new_direction)
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            ast_one = Asteroid(self.position.x, self.position.y, new_radius)
            ast_two = Asteroid(self.position.x, self.position.y, new_radius)

            ast_one.velocity = directio_one * 1.2
            ast_two.velocity = directio_two * 1.2



        self.kill()
        
