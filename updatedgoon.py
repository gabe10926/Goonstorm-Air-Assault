import pygame
import random


class Game:
    def __init__(self,screen):
        ##defining the screen
        self.screen = screen
        self.WIDTH = 1280
        self.HEIGHT = 800
        pygame.init()
        self.clock = pygame.time.Clock()

        #font 
        self.font = pygame.font.Font(None, 36)

        #background
        self.background = pygame.image.load("images/background2.jpeg")
        self.background = pygame.transform.scale(self.background, (self.WIDTH, self.HEIGHT))

        #needing two postions to create visual scrolling 
        self.bg_y1 = 0
        self.bg_y2 = -self.HEIGHT
        #higher speed = faster scroll
        self.SCROLL_SPEED = 1.2

        #game stats 
        self.health = 100
        self.score = 0
        self.hpFlash = False
        self.flash_time = 0

        #sprite groups
        self.all_sprites = pygame.sprite.Group()
        self.lasers = pygame.sprite.Group()
        self.goons = pygame.sprite.Group()

        #setting the game to inactive so it doesn't run
        self.active = False
        

    def start(self):
        ## clearing the sprites groups so we can't duplicate plane when going in and out of the game menu
        self.all_sprites.empty()
        self.lasers.empty()
        self.goons.empty()
        ##creating the plane and adding it to all sprites
        self.plane = Plane(self)
        self.all_sprites.add(self.plane)
        self.bg_y1 = 0
        self.bg_y2 = -self.HEIGHT
        ##turning the game on
        self.active = True


    def stop(self):
        ## if this is called it turns the game off
        self.active = False
        
    def update(self, events):
        ## if the game is off
        if not self.active:
            return ##stops the update function from running.
        
        #sets the fps to 60
        self.clock.tick(60)
        
        
        # Shooting
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    laser = Laser(self.plane.rect.centerx, self.plane.rect.top, self)
                    self.lasers.add(laser)
                    self.all_sprites.add(laser)

        # Background scroll
        self.bg_y1 += self.SCROLL_SPEED
        self.bg_y2 += self.SCROLL_SPEED

        if self.bg_y1 >= self.HEIGHT:
            self.bg_y1 = -self.HEIGHT
        if self.bg_y2 >= self.HEIGHT:
            self.bg_y2 = -self.HEIGHT
        
        #as time increases the game gets harder
        #double (//) because (/) will result in a decimal
        spawn_rate = max(10, 60 - pygame.time.get_ticks() // 1000)

        # Goon spawning based on the odds of landing on one
        if random.randint(1, spawn_rate) == 1:
            g = Goon(self)
            self.goons.add(g)
            self.all_sprites.add(g)

        # collision detection - plane hits goon
        if pygame.sprite.spritecollide(self.plane, self.goons, True):
            self.hpFlash = True
            self.flash_time = pygame.time.get_ticks()
            self.health -= 10

        # collisoin detection -laser hit goon
        if pygame.sprite.groupcollide(self.lasers, self.goons, True, True):
            self.score += 1

        #turn off flash fter 150ms
        if pygame.time.get_ticks() - self.flash_time > 150:
            self.hpFlash = False

        self.all_sprites.update()

        if self.health <= 0:
            self.stop()


        #updating all sprites in main loop
        self.all_sprites.update()
        
    def draw(self):
        # placing background
        self.screen.blit(self.background, (0, self.bg_y1))
        self.screen.blit(self.background, (0, self.bg_y2))
        self.all_sprites.draw(self.screen)

        ## draw the HP flash on plane if hit
        if self.hpFlash:
            pygame.draw.rect(self.screen, (255,0,0), (self.plane.rect.x, self.plane.rect.y, 120, 120))
        
        ##draw the score
        Screen_score = self.font.render(f"Goons Killed: {self.score}", True, (255, 0,255))
        self.screen.blit(Screen_score, (10,50))

        ##draw the helath bar
        self.draw_HP()
        pygame.display.flip()

    def draw_HP(self):
        ## calculate health bar length
        bar_level = 190 - 190 * (1 - (self.health / 100))
        ## draw health bar background (black)
        pygame.draw.rect(self.screen, (0, 0, 0), (10, 10, 200, 23))
        ## draw health bar red background
        pygame.draw.rect(self.screen, (230, 0, 0), (14, 14, 190, 15))
        ## draw health bar green (current health)
        pygame.draw.rect(self.screen, (0, 255, 0), (14, 14, bar_level, 15))


#creating plane
class Plane(pygame.sprite.Sprite):
    def __init__(self, game):
        super().__init__()
        #create and sizing
        self.image = pygame.image.load("images/plane3.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (120, 120))
        #position on screen
        self.rect = self.image.get_rect(center=(300, 680))
        self.speed = 5
        self.game = game

    def update(self):
        #moving based on player input
        keys = pygame.key.get_pressed()
        #keep plane in boundry
        if keys[pygame.K_LEFT] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < self.game.WIDTH:
            self.rect.x += self.speed
        if keys[pygame.K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] and self.rect.bottom < self.game.HEIGHT:
            self.rect.y += self.speed


# laser
class Laser(pygame.sprite.Sprite):
    def __init__(self, x, y,game):
        self.game = game
        super().__init__()
        #create and sizing
        self.image = pygame.image.load("images/laserbug.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (40, 60))
        #starting in the middle bottom of the plane
        self.rect = self.image.get_rect(midbottom=(x, y))
        self.speed = 10

    def update(self):
        #laser shooting up
        self.rect.y -= self.speed
        #laser dies when off screen
        if self.rect.bottom < 0:
            self.kill()


# making goon
class Goon(pygame.sprite.Sprite):
    def __init__(self, game):
        super().__init__()
        #passing in the game so the Goon calss has accesss to the self.height and self.width
        self.game = game
        #creating goon
        self.image = pygame.image.load("images/pinkygoon.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (90, 60))
        #randomly placed but not off screen
        x = random.randint(0, self.game.WIDTH - 90)
        self.rect = self.image.get_rect(midtop=(x, -50))
        self.speed = 3

        

    def update(self):
        #goon goes down
        self.rect.y += self.speed
        # position changing
    # going side to side
        if self.rect.x < self.game.plane.rect.x:
            self.rect.x += 1   #right
        elif self.rect.x > self.game.plane.rect.x:
            self.rect.x -= 1   #left

        #too far down and the goon will delete
        if self.rect.top > self.game.HEIGHT:
            self.kill()







