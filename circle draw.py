import pygame
screen=pygame.display.set_mode((600,600))
title=pygame.display.set_caption("circle draw")
red=(255,0,0)
blue=(0,255,200)
yellow=(255,255,0)
purple=(175,0,100)
green=(0,255,0)
pink=(255,192,203)


class mycircle():
    def __init__(self,color,position,radius,width=0):
        self.color = color
        self.position = position
        self.radius = radius
        self.width = width
        self.screen = screen

    def draw(self):
        pygame.draw.circle(self.screen,self.color,self.position,self.radius,self.width)
        
    def grow(self,r):
        self.radius += r
        pygame.draw.circle(self.screen,self.color,self.position,self.radius,self.width)

circle1 = mycircle(yellow,(400,400),50,0)
circle2 = mycircle(blue,(200,400),50,0)
circle3 = mycircle(purple,(400,200),50,0)

running=True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            screen.fill("white")
            circle1.draw()
            circle2.draw()
            circle3.draw()
            

        elif event.type == pygame.MOUSEBUTTONUP:
            circle1.grow(4)
            circle2.grow(6)
            circle3.grow(7)
            pygame.display.update()
        
        elif event.type == pygame.MOUSEMOTION:
            pos=pygame.mouse.get_pos()
            green_circle=mycircle(pink,pos,10)
            green_circle.draw()
            pygame.display.update()
            pygame.display.update()


pygame.quit()
