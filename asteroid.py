from circleshape import *
from constants import ASTEROID_MIN_RADIUS
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)


    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2 )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        ran = random.uniform(20,50)
        vel1 = self.velocity.rotate(ran) * 1.2
        vel2 = self.velocity.rotate(-ran) * 1.2
        radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid = Asteroid(self.position.x, self.position.y, radius)
        asteroid.velocity = vel1

        asteroid2 = Asteroid(self.position.x, self.position.y, radius)
        asteroid2.velocity = vel2
