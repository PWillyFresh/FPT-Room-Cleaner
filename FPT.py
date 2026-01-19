# ------------------------------------------------------------
# File Name: FPT.pyy
# Assignment: Room Cleaner Minigame 
# Description:this is my ftp for my computer science class grade 11
# This program shows a simple menu system for a room
# cleaning game using pygam
# ------------------------------------------------------------

import pygame
import sys

pygame.init()

# -------------------- WINDOW --------------------
screen = pygame.display.set_mode((960, 720))
pygame.display.set_caption("Room Cleaner")
clock = pygame.time.Clock()

# -------------------- GAME STATES --------------------
menu = "menu"
how = "how"
game = "game"
state = menu

# -------------------- IMAGES --------------------
background = pygame.image.load("images/Bedroom1.png")
background = pygame.transform.scale(background, (960, 720))

start_img = pygame.image.load("images/buttonstart.png")
how_img = pygame.image.load("images/buttonHowTo.png")
home_img = pygame.image.load("images/buttonBack.png")
bin_img = pygame.image.load("images/basket.png")
start_rect = start_img.get_rect(center=(480, 360))
how_rect = how_img.get_rect(center=(480, 440))
home_rect = home_img.get_rect(topleft=(20, 20))

# -------------------- FONT --------------------
font_big = pygame.font.Font("fonts/minecraft.ttf", 64)
font_small = pygame.font.Font("fonts/minecraft.ttf", 28)

title = font_big.render("Room Cleaner", True, (255, 255, 255))
instructions = font_small.render(
    "clean your room by collecting clothe dont get distracted by video games!!!",
    True, (255, 255, 255)
)
how_text = font_small.render(
    "Catch clothes with the basket, and avoid distractions.",
    True, (255, 255, 255)
)

# -------------------- SOUND --------------------
click = pygame.mixer.Sound("sounds/pop.wav")
pygame.mixer.music.load("sounds/menumusic.mp3")
pygame.mixer.music.play(-1)

# -------------------- LOOP --------------------
running = True
while running:
    clock.tick(60) # cap frames so no crash
    mouse = pygame.mouse.get_pos() # getting mouse position for button detection & such

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if state == menu:
                if start_rect.collidepoint(mouse):
                    click.play()
                    state = game
                    pygame.mixer.music.load("sounds/gameloop.mp3")
                    pygame.mixer.music.play(-1)

                if how_rect.collidepoint(mouse):
                    click.play()
                    state = how

            elif state != menu:
                if home_rect.collidepoint(mouse):
                    click.play()
                    state = menu
                    pygame.mixer.music.load("sounds/menumusic.mp3")
                    pygame.mixer.music.play(-1)

    # -------------------- DRAW --------------------
    screen.blit(background, (0, 0))

    if state == menu:
        screen.blit(title, (300, 150))
        screen.blit(instructions, (80, 260))

        if start_rect.collidepoint(mouse):
            big = pygame.transform.scale(start_img, (220, 90))
            screen.blit(big, big.get_rect(center=start_rect.center))
        else:
            screen.blit(start_img, start_rect)

        screen.blit(how_img, how_rect)

    if state == how:
        screen.blit(title, (300, 150))
        screen.blit(how_text, (200, 320))
        screen.blit(home_img, home_rect)

    if state == game:
        game_text = font_small.render("player is in the gaem!", True, (255, 255, 255))
        screen.blit(bin_img, (500,500))
        screen.blit(game_text, (350, 360))
        screen.blit(home_img, home_rect)

    pygame.display.flip()

pygame.quit()
sys.exit()
