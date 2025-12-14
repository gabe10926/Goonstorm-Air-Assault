import pygame


# this is the button class that I will call from my 
# main game file for increased modularity

class Button():
    def __init__(self,x,y,image,scale):
        width = image.get_width()
        height = image.get_height()
        self.image = pygame.transform.scale(image, (int(width * scale), int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x,y)
        self.clicked = False

    def draw(self, surface):
        action = False
        #gets the mouse position
        mousePosition = pygame.mouse.get_pos()


        #check if the mouse is hovering ove the buton and whether it was clicked
        if self.rect.collidepoint(mousePosition): #hovering
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                action = True

        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False

        # draw function on screen
        surface.blit(self.image, (self.rect.x, self.rect.y))

        return action #returns true or false


