import keyboard  # using module keyboard
import pygame

def game():
    black = (0,0,0)
    red = (255,0,0)
    run_me = True

    screen_size = screen_width, screen_height = 600, 400
    screen = pygame.display.set_mode(screen_size)
    pygame.display.set_caption('My beautiful game')

    clock = pygame.time.Clock()
    fps_limit = 60

    #circle 
    colorcircle = (red)
    posx = 300
    posy = 200
    circle = pygame.draw.circle(screen, colorcircle, (posx, posy), 50)

    while run_me:
        clock.tick(fps_limit) 

        if keyboard.is_pressed('a'):
            posx -= 10
        if keyboard.is_pressed('d'):
            posx += 10
        if keyboard.is_pressed('w'):
            posy -= 10
        if keyboard.is_pressed('s'):
            posy += 10                
        if keyboard.is_pressed('q'):
            run_me = False                
        
        screen.fill(black)
        pygame.draw.circle(screen, colorcircle, (posx, posy), 50)
        pygame.display.flip()

    pygame.quit()

game()