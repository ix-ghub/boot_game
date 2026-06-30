import pygame
import random
from circleshape import *
from constants import *
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            rangl = random.uniform(20, 50)
            new_1 = self.velocity.rotate(rangl)
            new_2 = self.velocity.rotate(-rangl)
            new_rad = self.radius - ASTEROID_MIN_RADIUS
            ass1 = Asteroid(self.position.x, self.position.y, new_rad)
            ass2 = Asteroid(self.position.x, self.position.y, new_rad)
            ass1.velocity= new_1 * 1.2
            ass2.velocity = new_2 *1.2