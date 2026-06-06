from pygame import *

win_widht = 700
win_height = 500

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y,size_x,size_y):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image), (size_x,size_y))
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Pelmen(GameSprite):
    


        
window = display.set_mode((win_widht, win_height))
background = transform.scale(image.load("фон.jpg"), (win_widht, win_height))

img_pelmen = 'пельмень.png'

clock = time.Clock()
FPS = 60

finish = False
game = True
while game:

    for e in event.get():
        if e.type == QUIT:
            game = False


            

    if not finish:
        window.blit(background,(0,0))

        pelmen.update()
        pelmen.draw(window)

        display.update()
    time.delay(FPS)