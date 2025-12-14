import pygame
import button
from save import Save
import Sliders
from updatedgoon import Game

##instantiate the classes your importing

pygame.init()
pygame.mixer.init()


#create the game window
screenWidth = 1280
screenHeight = 800

#game variables
paused = False
game_state = "home"

screen = pygame.display.set_mode((screenWidth, screenHeight))
game = Game(screen)

#save
save = Save(game)

#slider
volSlider = Sliders.Slider(pos=(640, 400), size=(1000, 500), initial_val=0.5, min_val=0, max_val=1)



#fonts
font = pygame.font.SysFont("arialblack", 40)

#colors
textColor = (255, 255, 255)

#load sounds
BGMusic =  pygame.mixer.Sound("Sound/Music.mp3")

#play background music
BGMusic.play(loops=-1) ##loops=-1 gets it to repeat

#volume
volume = 0.5\

#font size
font_size = 40
font_size2 = 100
largerFont = pygame.font.SysFont("Arial", font_size)
nameFont = pygame.font.SysFont("Ariel", font_size2)



#button images
play_img = pygame.image.load("images/Play.png").convert_alpha()
save_img = pygame.image.load("images/Save.png").convert_alpha()
settings_img = pygame.image.load("images/Settings.png").convert_alpha()
exit_img = pygame.image.load("images/Exit.png").convert_alpha()
back_img = pygame.image.load("images/Back.png").convert_alpha()

# creating the main background image
mainBG = pygame.image.load("images/MainBG.png").convert_alpha()
mainBG = pygame.transform.scale(mainBG, (1280, 800))

#create buttons
play_button = button.Button(50,25, play_img,0.15)
save_button = button.Button(50,175 , save_img, 0.15)
settings_button = button.Button(50, 325, settings_img, 0.15)
exit_button = button.Button(55,450, exit_img, 0.35)
back_button = button.Button(1150, 10, back_img, 0.3)


# function for displaying text
# takes in the text in the form of a string, the font I using, the color of the text, and the x and y cordinates of where the text is being drawn
def drawText(text, font, textColor, x, y):
    img = font.render(text, True, textColor)
    screen.blit(img, (x,y))


#game loop
running = True
while running:
    ##sets the variable events to the event that is seen wen the collector function in pygame is ran
    events = pygame.event.get()
    
    #controlling the vonlume of the sounds
    BGMusic.set_volume(volume) # sets volume at the set volume level for the BG music 
    screen.blit(mainBG, (0,0))
    
    


    # check what state the game is in and display correct buttons accordingly, also includes button functionality
    if game_state == "home":
        pygame.display.set_caption(("Home"))

        #home screen
        if play_button.draw(screen):
            game_state = "game"
        if save_button.draw(screen):
            save.save("save_game_data.txt")
        if settings_button.draw(screen):
            game_state = "settings"
        if exit_button.draw(screen):
            running = False
        #setting the title
        title = nameFont.render("Goon Storm Air Assault", True, (255,255,255))
        screen.blit(title, (400,15))

        ##displaying the high score from the dictionary
        highScore = largerFont.render(f"High Score: {save.game_data.get('score', 0)}", True, (255, 255, 255))
        screen.blit(highScore, (600,100))

    if game_state == "game":
        pygame.display.set_caption(("Goon Storm Air Assault"))

        if not game.active:
            game.start()
        game.update(events) 
        game.draw()

        ## if the health gets to 0 you go back to home
        if game.health <= 0:
            game_state = "home"
            game.health = 100
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    game.stop() 
                    game_state = "home"
        #put your game function in here and call it t

    if game_state == "settings":
        pygame.display.set_caption(("Settings"))
        ##creates text that says "volume:"
        text_surface = nameFont.render("Volume:", True, (255, 255, 255))
        screen.blit(text_surface, (200,50))
        if back_button.draw(screen):
            game_state = "home"
        for event in events:
            volSlider.handle_event(event)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    game_state = "home"
        volSlider.drawSlider(screen)
        volume = volSlider.get_value()
        

##event handler
    for event in events:
        if event.type == pygame.QUIT:
                running = False

    pygame.display.update()


pygame.quit()






