import pygame
import sys
from constants import *
from logger import log_state
from player import *
from asteroids import *
from asteroidfield import AsteroidField
from logger import *
from shot import *
def main():
	pygame.init()
	clock = pygame.time.Clock()
	dt = 0
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()
	AsteroidField.containers = (updatable)
	asteroid_field = AsteroidField()
	Asteroid.containers = (asteroids, updatable, drawable)
	Player.containers = (updatable, drawable)
	Shot.containers = (shots,updatable, drawable)
	player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
	while True:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		updatable.update(dt)
		for asteroid in asteroids:
			if player.collides_with(asteroid):
				log_event("player_hit")
				print ("Game Over!")
				sys.exit()
			for shot in shots:
				if asteroid.collides_with(shot):
					log_event ("asteroid_shot")
					asteroid.split()
					shot.kill()
		screen.fill("black")
		for draw in drawable:
			draw.draw(screen)
		pygame.display.flip()
		dt = clock.tick(60)/1000
if __name__ == "__main__":
    main()
