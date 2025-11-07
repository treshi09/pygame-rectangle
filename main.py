#Write a program to create a Pygame window with a rectangle in it. Keep the background colour as - black RGB(0,0,0) and color of the rectangle as blue (0, 125, 255). Position the rectangle anywhere on the screen. Try changing the values of top, left, height and width to see how the position and size of the rectangle changes.

import pygame

pygame.init()

# Create the display surface object of specific dimension.

window = pygame.display.set_mode((400, 400))

# Fill the screen with white color

window.fill((255, 255, 255))
done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    pygame.draw.rect=(window, (0, 125, 255), (50, 50,200, 100))
    pygame.display.flip()