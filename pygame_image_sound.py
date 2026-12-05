import math

import pygame
import random

pygame.init()
random.seed()
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

size=(700, 500)
screen=pygame.display.set_mode(size)
pygame.display.set_caption("My Game2026")

done = False
clock = pygame.time.Clock()

background_image = pygame.image.load("background.jpg").convert()
player_image = pygame.image.load("player.png").convert()
player_image=pygame.transform.scale(player_image, (50, 150))
player_image.set_colorkey(WHITE)
#tree_image = pygame.image.load("tree.png").convert()
#tree_image=pygame.transform.scale(tree_image, (100, 100))
#tree_image.set_colorkey(BLACK)  
tree_image=pygame.image.load("tree.png").convert_alpha()
tree_image=pygame.transform.scale(tree_image, (100, 100))
van_image=pygame.image.load("van.png").convert_alpha()
van_image=pygame.transform.scale(van_image, (100, 100))


click_sound = pygame.mixer.Sound("click.wav")
pygame.mixer.music.load("bgmusic.wav")
pygame.mixer.music.play(-1)
 

def draw_stick_figure(screen,color,x,y):
    #head
    pygame.draw.ellipse(screen,color,[1+x,y,10,10],0)
    
    #legs
    pygame.draw.line(screen, color, [5+x,17+y],[10+x,27+y],2)
    pygame.draw.line(screen, color, [5+x,17+y],[x,27+y],2)

    #body
    pygame.draw.line(screen,RED,[5+x,17+y],[5+x,7+y],2)

    #arms
    pygame.draw.line(screen,RED, [5+x,7+y],[9+x,17+y],2)
    pygame.draw.line(screen,RED, [5+x,7+y],[1+x,17+y],2)





x=0
y=0
x_speed=0
y_speed=0

pygame.mouse.set_visible(False)

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        elif event.type == pygame.MOUSEBUTTONDOWN:
            click_sound.play()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                x_speed = -3
            elif event.key == pygame.K_RIGHT:
                x_speed = 3
            elif event.key == pygame.K_UP:
                y_speed = -3
            elif event.key == pygame.K_DOWN:
                y_speed = 3
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                x_speed = 0
            elif event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                y_speed = 0

    x += x_speed
    y += y_speed

    player_pos = pygame.mouse.get_pos()
    x1 = player_pos[0]
    y1 = player_pos[1]
    

    screen.blit(background_image, [0, 0])
    screen.blit(tree_image, [250, 250])
    draw_stick_figure(screen, RED, x1, y1)
    screen.blit(player_image, [x, y])
    screen.blit(tree_image, [100, 100])
    screen.blit(van_image, [400, 300])
    
    pygame.display.flip()
    clock.tick(60)



