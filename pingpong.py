from pygame import *



width = 700
height = 500
black = (200, 255, 255)

window = display.set_mode((width, height))
display.set_caption("Ping-Pong")

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
        self.speed = player_speed

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class PlayerR(GameSprite):
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_UP] and self.rect.top > 5:
            self.rect.y -= self.speed
        if keys_pressed[K_DOWN] and self.rect.bottom < height - 5:
            self.rect.y += self.speed

class PlayerL(GameSprite):
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_w] and self.rect.top > 5:
            self.rect.y -= self.speed
        if keys_pressed[K_s] and self.rect.bottom < height - 5:
            self.rect.y += self.speed

class Ball(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__(player_image, player_x, player_y, size_x, size_y, player_speed)
        self.x_direction = 1
        self.y_direction = 1

    def update(self):
        self.rect.x += self.speed * self.x_direction
        self.rect.y += self.speed * self.y_direction

        if self.rect.top <= 0 or self.rect.bottom >= height:
            self.y_direction *= -1

        if sprite.collide_rect(self, player_r) or sprite.collide_rect(self, player_l):
            self.x_direction *= -1

img_pong = 'pong.png'
img_ball = 'ball.png'

player_r = PlayerR(img_pong, width - 80, height // 2, 70, 100, 10)
player_l = PlayerL(img_pong, 20, height // 2, 60, 100, 10)
ball = Ball(img_ball, width // 2, height // 2, 30, 30, 4)

font.init()
font2 = font.Font(None, 36)
lose1 = font.render('PLAYER 1 LOSE!', True,(180,0,0))
lose2 = font.render('PLAYER 2 LOSE!', True,(180,0,0))

clock = time.Clock()
FPS = 60
game = True
finish = False
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if not finish:
        if ball.rect.x < 0:
            finish =True
            window.blit(lose1,(200,200))

        if ball.rect.right > width:
            finish = True          
            window.blit(lose2,(200,200))

        window.fill(black)
        
        player_r.update()
        player_l.update()
        ball.update()

        player_r.reset()
        player_l.reset()
        ball.reset()

        display.update()
        clock.tick(FPS)
