import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH

class Asteroid(CircleShape):
    def __init__(self, position, radius, velocity):
        super().__init__(position, radius, velocity)
        self.line_width = LINE_WIDTH
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, self.line_width)

    def update(self, dt):
        self.position += self.velocity * dt

