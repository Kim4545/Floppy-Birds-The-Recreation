import pygame

#variables
Player_x,Player_y = 50,50

def Display_player():
    display = pygame.Surface((Player_x,Player_y))
    display.fill((255,0,0)) 
    return display

def Postional_player_x(screen_x):
    return screen_x - Player_x 

def Postional_player_y(screen_y):
    return screen_y - Player_y 