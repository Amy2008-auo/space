import pygame,time,pyautogui
pygame.init()
W,H=pyautogui.size()
canvas=pygame.display.set_mode((W,H))
pygame.display.set_caption("space invader")
bg=pygame.transform.scale(pygame.image.load("space.png"),(W,H))
sw,sh=70,70
redship=pygame.transform.scale(pygame.image.load("spaceship.png"),(sw,sh))
yellowship=pygame.transform.scale(pygame.image.load("spaceship2.png"),(sw,sh))
redship=pygame.transform.rotate(redship,-90)
yellowship=pygame.transform.rotate(yellowship,90)
border=pygame.Rect(W/2-10,0,20,H)

def display(red,yellow):
    canvas.blit(bg,(0,0))
    pygame.draw.rect(canvas,"red",red)
    pygame.draw.rect(canvas,"yellow",yellow)

    canvas.blit(redship,(red.x,red.y))
    canvas.blit(yellowship,(yellow.x,yellow.y))
    pygame.draw.rect(canvas,"black",border)
   
def handleplayers(keypressed,red,yellow):
    if keypressed[pygame.K_RIGHT] and red.x+red.width<W:
        red.x+=10
    if keypressed[pygame.K_LEFT] and red.x>border.x+border.width:
        red.x-=10
    if keypressed[pygame.K_UP] and red.y>0:
        red.y-=10    
    if keypressed[pygame.K_DOWN] and red.y+red.height<H:
        red.y+=10

def main():
    red=pygame.Rect(W-100,H/2,70,70)
    yellow=pygame.Rect(100,H/2,sw,sh)
    while 1:
        display(red,yellow)
        for i in pygame.event.get():
            if i.type==pygame.QUIT:
                pygame.quit()
        keypressed=pygame.key.get_pressed()
        handleplayers(keypressed,red,yellow)

        pygame.display.update()

main()