# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
from player import Player
from constants import *


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    fpsClock = pygame.time.Clock()
    player_one = Player( SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 )
    dt = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        player_one.draw(screen)
        player_one.update(dt)
        pygame.display.flip()

        # limit the framerate to 60 FPS
        dt = fpsClock.tick(60) / 1000

if __name__ == "__main__":
    main()
