import pygame

#variables
Obstacles_x,Obstacles_y = 50,30

def Display_obstacles():    
    display = pygame.Surface((Obstacles_x,Obstacles_y))
    display.fill((0,255,0)) 
    return display

def Postional_obstacles_x(screen_x):
    return screen_x - Obstacles_x

# def Postional_obstacles_y(screen_y):
#     return screen_y - Obstacles_y 