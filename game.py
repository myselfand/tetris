import pygame
import random
import math
pygame.init()


    
class Tiles:
    def __init__(self):
       self.i_measures = ((0,0),(0,20),(0,40),(0,60))
       self.o_measures = ((20,20),(20,0),(0,0),(0,20))
       self.z_measures = ((20,0),(40,0),(40,20),(60,20))
       self.j_measures = ((0,20),(0,40),(0,60),(20,60))

       self.t_measures = ((0,20),(0,40),(0,60),(20,40))

       self.tiles = ["blue_pixel","green_pixel","red_pixel","purple_pixel","orange_pixel"]
    def reshape(self,filename):
        filename = pygame.image.load(f"tiles/{filename}.png")
        filename_scale = pygame.transform.scale(filename,(20,20))
        return filename_scale
    def go_down(self):
        pass


#create 2d array for this




class Game:
    def __init__(self,screen):
        self.blocks = 0

        self.all_lists = pygame.sprite.Group()

        self.tile1 = Tiles()

        
        self.screen = screen
    def run_events(self,running):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    print("LEFT!")
                if  event.key == pygame.K_RIGHT:
                    print("RIGHT")
            self.screen.fill((255,255,255))
            for i in range(4):

               self.screen.blit(self.tile1.reshape(self.tile1.tiles[0]),self.tile1.z_measures[i])

            
            pygame.display.flip()
     
    def draw_grid(self,screen):
        for i in range(0,500,10):
            for j in range(0,500,10):
                pygame.draw.line(screen,(255,255,255),(10,10),(i,j))

       
        

    def grid():
        pass
    def fit():
        pass
    def loose():
        pass
    def win():
        pass




def main():

    screen = pygame.display.set_mode((500,500))
    pygame.display.set_caption("Tetris")
    clock = pygame.time.Clock()

    game = Game(screen)
    running = True

    while running:
        game.run_events(running)
        game.draw_grid(screen)
  
      
       
        

if __name__ == "__main__":
    main()
