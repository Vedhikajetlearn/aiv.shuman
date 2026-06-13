import pygame,pyautogui

pygame.init()
w,h=pyautogui.size()
screen=pygame.display.set_mode((w,h))
pygame.display.set_caption("TWO PLAYER GAME")

bg=pygame.image.load("abandonedfactory.png")
bg=pygame.transform.scale(bg,(w+500,h+500))
soldier=pygame.transform.scale(pygame.image.load("soldier.png"),(300,300))
giant=pygame.transform.scale(pygame.image.load("giant.png"),(300,300))
fence=pygame.transform.scale(pygame.image.load("fence.jpg"),(40,h))
border=pygame.Rect(w/2-15,0,30,h)

def display(sr,gr):
    screen.fill("sky blue")
    screen.blit(bg,(-200,-200))
    # pygame.draw.rect(screen,"white",sr)
    # pygame.draw.rect(screen,"black",gr)
    pygame.draw.rect(screen,"grey",border)
    screen.blit(soldier,(sr.x-50,sr.y))
    screen.blit(giant,(gr.x-50,gr.y))

def handlemovement(sr,gr,keys):
    if keys[pygame.K_LEFT]:
        sr.x-=10
    if keys[pygame.K_RIGHT]:
        sr.x+=10
    if keys[pygame.K_UP]:
        sr.y-=10
    if keys[pygame.K_DOWN]:
        sr.y+=10
    
def main():
    sr=pygame.Rect(300,h/2,200,300)
    gr=pygame.Rect(w-600,h/2,200,300)
    while True:
        display(sr,gr)
        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit()
        keys=pygame.key.get_pressed()
        handlemovement(sr,gr,keys)
            
        pygame.display.update()
    
main()