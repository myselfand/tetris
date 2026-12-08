import pygame
import random
import math
pygame.init()

class Squares(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface([10,20])
        self.image.fill((0,255,0))
        self.rect = self.image.get_rect()
        
    def t_shape(self):
        pass
    def l_shape(self):
        pass
    def o_shape(self):
        for i in range(0,3,-1):
            for j in range(0,2,1):
                pass
        measures = ((20,20),(20,0),(0,0),(0,20))
    def i_shape(self):
        measures = ((0,0),(0,20),(0,40),(0,60))
        
    def z_shape(self):
        pass
    def j_shape(self):
        pass
    def s_shape(self):
        pass
#create 2d array for this
tiles = ["blue_pixel","green_pixel","red_pixel","purple_pixel","orange_pixel"]
i_measures = ((0,0),(0,20),(0,40),(0,60))
o_measures = ((20,20),(20,0),(0,0),(0,20))
z_measures = ((20,0),(40,0),(40,20),(60,20))
j_measures = ((0,20),(0,40),(0,60),(20,60))

t_measures = ((0,20),(0,40),(0,60),(20,40))
def reshape(filename):
   filename = pygame.image.load(f"tiles/{filename}.png")
   filename_scale = pygame.transform.scale(filename,(20,20))
   return filename_scale



class Game:
    def __init__(self,screen):
        self.blocks = 0
        self.square = Squares()
        self.all_lists = pygame.sprite.Group()
        self.all_lists.add(self.square)

        
        self.screen = screen
    def run_events(self,running):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            self.screen.fill((255,255,255))
            for i in range(4):

               self.screen.blit(reshape(tiles[0]),z_measures[i])

            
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
