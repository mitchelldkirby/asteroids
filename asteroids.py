from circleshape import *
from constants import *
from logger import *
import random
class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)
		self.x = x
		self.y = y
		self.radius = radius
	def draw(self, screen):
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
	def update(self, dt):
		self.position += self.velocity * dt		
	def split (self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		log_event ("asteroid_split")
		angle = random.uniform (20, 50)
		a = self.velocity.rotate (angle)
		b = self.velocity.rotate (-angle)
		new_radius = self.radius - ASTEROID_MIN_RADIUS
		new_asteroidA = Asteroid(self.position.x,self.position.y,new_radius)
		new_asteroidA.velocity = a * 1.2
		new_asteroidB = Asteroid(self.position.x,self.position.y, new_radius)
		new_asteroidB.velocity = b * 1.2
