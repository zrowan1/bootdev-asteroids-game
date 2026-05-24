import pygame
import random
from circleshape import *
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)
    
    def split(self) -> None:
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return None
        
        else:
            log_event("asteroid_split")
            random.uniform(20, 50)
            asteroid_one_rotation = self.velocity.rotate(random.uniform(20, 50))
            asteroid_two_rotation = self.velocity.rotate(random.uniform(-20, -50))
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid_one = Asteroid(self.position, self.position, new_radius)
            asteroid_two = Asteroid(self.position, self.position, new_radius)
            asteroid_one.velocity = asteroid_one_rotation * 1.2
            asteroid_two.velocity = asteroid_two_rotation * 1.2

