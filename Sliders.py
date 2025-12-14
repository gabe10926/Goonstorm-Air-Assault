import pygame

class Slider:
    def __init__(self, pos: tuple, size: tuple, initial_val: float, min_val: int, max_val: int): #tuples give me access to store (x, y) positions as 1 variable
        # center position of the slider
        self.pos = pos

        # stores the height and width of the slider(x being width, y being height)
        self.size = size

        #stores the minimum value the slider can reach 
        self.min = min_val

        #stores the maximum value the slider can reach
        self.max = max_val

        # gets the top left (x,y) position of the slider box to tell pygame so it can draw it 
        self.slider_left = pos[0] - size[0] // 2
        self.slider_top = pos[1] - size[1] // 2
        
        #creates the slider bar
        self.bar = pygame.Rect(self.slider_left, self.slider_top, size[0], size[1])

        # the thickness of the knob
        self.knob_width = 100

        # variable to see when the knob is being dragged
        self.dragging = False

        # the base position of the knob when the game launches(x= left side + the scaler of initial_val * the width of the bar - the 1/2 the width of the knob to account for pygame having the position of sprites be on the left side and not the center  )
        knob_x = self.slider_left + (initial_val * size[0]) - self.knob_width // 2

        #creating the knob( -4 and + 8 because the knob needs to be a lil taller than the bar)
        self.knob_rect = pygame.Rect(knob_x, self.slider_top - 4 , self.knob_width, size[1] + 8)

    def handle_event(self, event):
        # start dragging if the mouse clicks the knob
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.knob_rect.collidepoint(event.pos):
                self.dragging = True

        # stop dragging once the mouse stops clicking the knob
        if event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False

        # move knob if dragging = True
        if self.dragging:
            #getting the x position of the mouse
            mouse_x = pygame.mouse.get_pos()[0]
            # reasinging the knob's position to the mouse's position according the the x movement  to follow it 
            new_x = max(self.slider_left, min(mouse_x - self.knob_width // 2, self.slider_left + self.size[0] - self.knob_width))
            self.knob_rect.x = new_x

    def get_value(self):
        # gets the value of the slider based on the knob's position
        percent = (self.knob_rect.x - self.slider_left) / (self.size[0] - self.knob_width)
        return self.min + percent * (self.max - self.min)

    def drawSlider(self, screen):
        ##draws the slider
        pygame.draw.rect(screen, "darkgray", self.bar, border_radius=4)
        pygame.draw.rect(screen, "blue", self.knob_rect, border_radius=4)
