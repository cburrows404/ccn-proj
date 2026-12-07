import threading
import pygame
import socket
import sys
import random

name = "test"
posx = 300
posy = 200
colObjPosY = 0
score = 0
speed = 10
playing = True

def GameThread():
    pygame.init()
    background = (204, 230, 255)
    shapeColor = (0, 51, 204)
    textColor = (150,0,0)
    shapeColorOver = (255, 0, 204)
    
    fps = pygame.time.Clock()
    screen_size = screen_width, screen_height = 600, 400
    rect2 = pygame.Rect(0, 0, 75, 75)
    rect1 = pygame.Rect(0, 0, 25, 25)
    screen = pygame.display.set_mode(screen_size)
    pygame.display.set_caption('Welcome to CCN games')

    font = pygame.font.Font(None, 32)
    gameOverText = font.render('Game Over', True, textColor, background)
    gameOverTextRect = gameOverText.get_rect()
    gameOverTextRect.center = (screen_width// 2, screen_height // 2)
    global score
    scoreLabelText = font.render(f"Score: {score}", True, textColor, background)
    scoreLabelTextRect = gameOverText.get_rect()
    scoreLabelTextRect.center = (screen_width//9, screen_height//9)

    colorRect = (shapeColor)
    colorRect2 = (shapeColorOver)
    global posx 
    global posy 
    global colObjPosY
    global spawn
    
    spawn = True
    colObjPosX=random.randint(0,screen_width)
    while playing:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        #colObjPosY+=1
        screen.fill(background)
        rect1.center = (posx, posy) #player rect
        rect2.center = (colObjPosX , colObjPosY)
        collision = rect1.colliderect(rect2)
        pygame.draw.rect(screen, colorRect, rect1)
        screen.blit(scoreLabelText, scoreLabelTextRect)
        if spawn:
            
            colObjPosX = (random.randint(0,screen_width))
            #rect2.center = ( , colObjPosY)
            spawn = False

        if collision:
            pygame.draw.rect(screen, colorRect2, rect2, 6, 1)
            spawn = True
            colObjPosY = 0
            score+=1
            scoreLabelText = font.render(f"Score: {score}", True, textColor, background)

        else:
            pygame.draw.rect(screen, colorRect, rect2, 6, 1)
            if score<=5:
                colObjPosY+=1
            elif score<=10:
                colObjPosY+=2
            elif score<=20:
                colObjPosY+=4
            elif score<=40:
                colObjPosY+=6
            if colObjPosY>=screen_height:
                spawn=False
                screen.blit(gameOverText,gameOverTextRect)
        pygame.display.update()
        fps.tick(60)


def ServerThread():
    global posy
    global posx
    global colObjPosY
    global score
    global speed
    # get the hostname
    host = socket.gethostbyname(socket.gethostname())
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    host = s.getsockname()[0]
    s.close()
    print(host) # has the ip address fo
    port = 5000  # initiate port no above 1024

    server_socket = socket.socket()  # get instance
    # look closely. The bind() function takes tuple as argument
    server_socket.bind((host, port))  # bind host address and port together
    print("Server enabled...")
    # configure how many client the server can listen simultaneously
    server_socket.listen(2)
    conn, address = server_socket.accept()  # accept new connection
    print("Connection from: " + str(address), flush=True)   
    global playing
    while playing:       
        # receive data stream. it won't accept data packet greater than 1024 bytes
        data = conn.recv(1024).decode()
        if not data:
            # if data is not received break
            break
        #colObjPosY+=1
        if score<=5:
            speed=10
        elif score<=10:
            speed=15
        elif score<=20:
            speed=25
        elif score<=40:
            speed=35
        print("from connected user: " + str(data))
        print("collidable y: "+str(colObjPosY))
        if(data == 'w'):
            posy -= speed
        if(data == 's'):
            posy += speed
        if(data == 'a'):
            posx -= speed
        if(data == 'd'):
            posx += speed
        if(data == 'q'):
            playing = False
            print("quitting game")
    conn.close()  # close the connection


t1 = threading.Thread(target=GameThread, args=[])
t2 = threading.Thread(target=ServerThread, args=[])
t1.start()
t2.start()