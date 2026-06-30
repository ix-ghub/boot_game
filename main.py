import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import *
from asteroid import *
from asteroidfield import *
from shot import *

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver} Screen width: {SCREEN_WIDTH} Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0.0
    points = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(f"Points: {points}")
    updatable = pygame.sprite.Group()

    drawable = pygame.sprite.Group()

    asteroids = pygame.sprite.Group()

    shots = pygame.sprite.Group()

    Shot.containers = (shots, drawable, updatable)
    
    AsteroidField.containers = (updatable)

    Asteroid.containers = (asteroids, updatable, drawable)

    Player.containers = (updatable, drawable)

    assfield = AsteroidField()

    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    running = True
    while running:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        dt = clock.tick(60) / 1000
        for thing in updatable:
            thing.update(dt)
        for ass in asteroids:
            if ass.collides_with(player) is True:
                log_event("player_hit")
                print(f"Game over! Final Score:{points}")
                sys.exit()
        for ass in asteroids:
            for shot in shots:
                if ass.collides_with(shot) is True:
                    log_event("asteroid_shot")
                    ass.split()
                    shot.kill()
                    points += 1
                    pygame.display.set_caption(f"Points: {points}")
        for stuff in drawable:
            stuff.draw(screen)
        pygame.display.flip()  
        
        
if __name__ == "__main__":
    main()
