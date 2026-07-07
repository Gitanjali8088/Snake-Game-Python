import pygame, random, sys

pygame.init()
W,H,C=800,600,20
screen=pygame.display.set_mode((W,H))
pygame.display.set_caption("Snake Game")
clock=pygame.time.Clock()
font=pygame.font.SysFont(None,32)

GREEN=(40,180,60);DG=(20,120,40);RED=(220,50,50);WHITE=(255,255,255)
BG1=(170,215,81);BG2=(162,209,73)

def food_pos(snake):
    while True:
        p=(random.randrange(0,W,C),random.randrange(0,H,C))
        if p not in snake:return p

def draw_grid():
    for y in range(0,H,C):
        for x in range(0,W,C):
            pygame.draw.rect(screen,BG1 if ((x+y)//C)%2==0 else BG2,(x,y,C,C))

def draw_snake(snake,dir):
    for i,(x,y) in enumerate(snake):
        col=DG if i==0 else GREEN
        pygame.draw.circle(screen,col,(x+C//2,y+C//2),C//2-1)
        if i==0:
            cx,cy=x+C//2,y+C//2
            if dir==(C,0):
                eyes=[(cx+4,cy-4),(cx+4,cy+4)]
            elif dir==(-C,0):
                eyes=[(cx-4,cy-4),(cx-4,cy+4)]
            elif dir==(0,-C):
                eyes=[(cx-4,cy-4),(cx+4,cy-4)]
            else:
                eyes=[(cx-4,cy+4),(cx+4,cy+4)]
            for ex,ey in eyes:
                pygame.draw.circle(screen,WHITE,(ex,ey),2)

def game():
    snake=[(200,200),(180,200),(160,200)]
    d=(C,0)
    food=food_pos(snake)
    score=0
    speed=10
    while True:
        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit();sys.exit()
            if e.type==pygame.KEYDOWN:
                if e.key==pygame.K_UP and d!=(0,C): d=(0,-C)
                if e.key==pygame.K_DOWN and d!=(0,-C): d=(0,C)
                if e.key==pygame.K_LEFT and d!=(C,0): d=(-C,0)
                if e.key==pygame.K_RIGHT and d!=(-C,0): d=(C,0)
        hx,hy=snake[0]
        nh=(hx+d[0],hy+d[1])
        if nh[0]<0 or nh[0]>=W or nh[1]<0 or nh[1]>=H or nh in snake:
            return score
        snake.insert(0,nh)
        if nh==food:
            score+=1
            speed=min(25,10+score//2)
            food=food_pos(snake)
        else:
            snake.pop()
        draw_grid()
        pygame.draw.circle(screen,RED,(food[0]+C//2,food[1]+C//2),C//2-2)
        draw_snake(snake,d)
        screen.blit(font.render(f"Score: {score}",True,WHITE),(10,10))
        pygame.display.flip()
        clock.tick(speed)

while True:
    s=game()
    while True:
        draw_grid()
        t1=font.render("GAME OVER",True,WHITE)
        t2=font.render(f"Score: {s}",True,WHITE)
        t3=font.render("Press R to Restart or Q to Quit",True,WHITE)
        screen.blit(t1,(330,240));screen.blit(t2,(355,280));screen.blit(t3,(220,330))
        pygame.display.flip()
        for e in pygame.event.get():
            if e.type==pygame.QUIT: pygame.quit();sys.exit()
            if e.type==pygame.KEYDOWN:
                if e.key==pygame.K_r: raise_loop=False; break
                if e.key==pygame.K_q: pygame.quit();sys.exit()
        else:
            continue
        break
