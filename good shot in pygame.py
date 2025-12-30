import pygame
import random

pygame.init()

TITLE = "GOOD SHOT"
WIDTH = 500
HEIGHT = 500
FPS = 60

PURPLE = (110, 10, 100)
WHITE = (255, 255, 255)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(TITLE)

zombie_image = pygame.image.load('zombie.png')
zombie_rect = zombie_image.get_rect()

message = ""

def place_zombie():
    zombie_rect.x = random.randint(50, WIDTH - 50)
    zombie_rect.y = random.randint(50, HEIGHT - 50)

running = True
place_zombie()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if zombie_rect.collidepoint(event.pos):
                message = "Good Shot"
                place_zombie()
            else:
                message = "You Missed"

    screen.fill(PURPLE)
    screen.blit(zombie_image, zombie_rect)
    font = pygame.font.Font(None, 40)
    text = font.render(message, True, WHITE)
    screen.blit(text, (250 - text.get_width() // 2, 10))

    pygame.display.flip()

pygame.quit()
