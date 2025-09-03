from pygame import*
from random import*
win_width= 700
win_height= 500
window = display.set_mode((700,500))
display.set_caption("PingPong")
RGBColor= (0,255,0)
FPS = 60
clock = time.Clock()
FPS = 60
ball = "tenis_ball.png"
paddle="racket.png"
class GameSprite(sprite.Sprite):
    def __init__(self,player_image,play_width,play_height,player_x,player_y,speed):
        super().__init__()
        self.image= transform.scale(image.load(player_image),(65,65))
        self.speed= speed
        self.rect=self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image,(self.rect.x,self.rect.y))
class Player(GameSprite):
    def update_r(self):
        keys_pressed= key.get_pressed()
        if keys_pressed[K_LEFT] and (self.rect.x>10):
            self.rect.y -= self.speed
        if keys_pressed[K_RIGHT] and (self.rect.x< win_height-5):
            self.rect.y += self.speed
    def update_l(self):
        keys_pressed= key.get_pressed()
        if keys_pressed[K_w] and (self.rect.x>10):
            self.rect.y -= self.speed
        if keys_pressed[K_r] and (self.rect.x< win_height5):
            self.rect.y += self.speed   
window.fill(RGBColor)

p1 = Player(paddle,4,25,30,200,5)
p2 = Player(paddle,4,25,480,200,5)
      
        
doing = True
finish = False
while doing:
    for e in event.get():
        if e.type == QUIT:
            doing=False
    if finish != True:
        window.fill(RGBColor)
        p1.update_r()
        p2.update_l()
        p1.reset()
        p2.reset()
    display.update()
    clock.tick(FPS)                