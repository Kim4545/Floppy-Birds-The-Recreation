import pygame
from sys import exit 
import player
import obstacles

#variables
X_SCREEN,Y_SCREEN = 1080,720
FPS = 60
Object_Speed = 5

#dont give a fk variables
moving_ob = X_SCREEN

pygame.init()
SCREEN = pygame.display.set_mode((X_SCREEN,Y_SCREEN))
pygame.display.set_caption("Flopy Birds Recreation")


def main():
    
    clock = pygame.time.Clock()    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        
        SCREEN.fill((0,0,0))

         
        Fun_Obstacles(Object_Speed)
        Fun_Player()
        # SCREEN.blit(obstacles.Display_obstacles(),(obstacles.Postional_obstacles_x(X_SCREEN-obstacles.Obstacles_x),obstacles.Postional_obstacles_y(Y_SCREEN-obstacles.Obstacles_y)))
              
        pygame.display.update()
        clock.tick(FPS) 
        
#function obstacles
def Fun_Obstacles(speed):    
    global moving_ob
    moving_ob -= speed
    
    if(moving_ob + obstacles.Obstacles_x < 0):
        moving_ob = X_SCREEN

    SCREEN.blit(obstacles.Display_obstacles(),(moving_ob,0))
    
#function player
def Fun_Player():
    SCREEN.blit(player.Display_player(),(35,Y_SCREEN/2 - player.Player_y))

if __name__ =="__main__":
    main()