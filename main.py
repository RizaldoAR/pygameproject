import pygame

pygame.mixer.init()
pygame.mixer.music.load("assets/music/bg.mp3")
pygame.mixer.music.play()

# mengatur jendela
pygame.init()
screen = pygame.display.set_mode((1280, 720))
fps = pygame.time.Clock()

player_pos = pygame.Vector2(100,100)


class GameSprite(pygame.sprite.Sprite):
 #class constructor
   def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
       #Call for the class (Sprite) constructor:
       pygame.sprite.Sprite.__init__(self)


       #every sprite must store the image property
       self.image = pygame.transform.scale(pygame.image.load(player_image), (size_x, size_y))
       self.speed = player_speed


       #every sprite must have the rect property – the rectangle it is fitted in
       self.rect = self.image.get_rect()
       self.rect.x = player_x
       self.rect.y = player_y

 #method drawing the character on the window
   def reset(self):
       screen.blit(self.image, (self.rect.x, self.rect.y))

#main player class
class Player(GameSprite):
   #method to control the sprite with arrow keys
   def update(self):
       keys = pygame.key.get_pressed()
       if keys[pygame.K_LEFT] and self.rect.x > 5:
           self.rect.x -= self.speed
       if keys[pygame.K_RIGHT] and self.rect.x < screen.get_width() - 80:
           self.rect.x += self.speed
 #method to "shoot" (use the player position to create a bullet there)
   def fire(self):
       pass
   
ship = Player("assets/img/mu.png", 5, screen.get_height() - 100, 80, 100, 10)





running = True
while running:
    #mengatur quit saat dipencet (X)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # screen diisi warna purple
    screen.fill("purple")

    ship.update()
    ship.reset()
    pygame.draw.circle(screen, "red", player_pos, 40)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos.y -= 300 * dt
    if keys[pygame.K_s]:
        player_pos.y += 300 * dt
    if keys[pygame.K_a]:
        player_pos.x -= 300 * dt
    if keys[pygame.K_d]:
        player_pos.x += 300 * dt
    if keys[pygame.K_SPACE]:
        pygame.mixer.music.pause()
        pygame.mixer.music.load("assets/music/bg2.mp3")
        pygame.mixer.music.play()

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = fps.tick(60) / 1000

pygame.quit()