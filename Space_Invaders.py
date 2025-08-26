import pygame
import sys
import random


pygame.init() #init = initialize


screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Space Invaders")


WHITE = (255,255,255)
GREEN = (0,255,0)
RED = (255,0,0)
BLACK = (0,0,0)
LIGHT_BLUE = (0,0,144)


player_speed = 8
bullet_speed = 15
alien_speed = 1
bullet_fired = False
num_aliens = 10
level = 1
max_levels = 3
score = 0
font = pygame.font.SysFont("Comic Sans MS", 24)

alien_image = pygame.image.load("Images/PURPLEGUY.png").convert_alpha()
alien_image = pygame.transform.scale(alien_image, (60,60))

player_image = pygame.image.load("Images/PLAYER.png").convert_alpha()
player_image = pygame.transform.scale(player_image, (50,50))

player = pygame.Rect(screen_width // 2, screen_height - 70, 50, 50)

bullet = pygame.Rect(0, 0, 5, 10)
bullet_countdown = 0

aliens = [pygame.Rect(i * (screen_width // num_aliens), 20, 60, 60) for i in range(num_aliens)]


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: #checking
            pygame.quit() #quitting
            sys.exit()
    
    screen.fill(BLACK)
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and player.left > 0:
        player.left -= player_speed
    
    if keys[pygame.K_RIGHT] and player.right < screen_width:
        player.left += player_speed
    
    if keys[pygame.K_SPACE] and bullet_countdown <= 0:
        bullet_fired = True
        bullet.left = player.left + player.width // 2 - bullet.width // 2
        bullet.top = player.top - bullet.height
        bullet_countdown = 10

    if bullet_fired:
        bullet.top -= bullet_speed
        if bullet.top < 0:
            bullet_fired = False
    
    for alien in aliens:
        alien.left += alien_speed
        if alien.left <= 0 or alien.right >= screen_width:
            alien_speed = -alien_speed
            
            for a in aliens: #for a in aliens is the same thing alien in aliens (still in for loop)
                a.top += 20
            break
    
    for alien in aliens:
        if bullet.colliderect(alien) and bullet_fired:
            aliens.remove(alien)
            bullet_fired = False
            score += 100

    for alien in aliens:
        if alien.colliderect(player) or alien.top >= screen_height - player.height:
            pygame.quit()
            sys.exit()
    
    if len(aliens) == 0 and level < max_levels:
        level += 1
        num_aliens += 2
        aliens = [pygame.Rect(i * (screen_width // num_aliens), 20, 60, 60) for i in range(num_aliens)]
        bullet_fired = False
        bullet_countdown = 0
    
    screen.blit(player_image, player)

    if bullet_fired:
        pygame.draw.rect(screen, WHITE, bullet)

    for alien in aliens:
        screen.blit(alien_image, alien)

    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    level_text = font.render(f"Level: {level}", True, WHITE)
    screen.blit(level_text, (10, 40))

    pygame.display.flip()
    pygame.time.delay(10)

    if bullet_countdown > 0:
        bullet_countdown -= 1
     