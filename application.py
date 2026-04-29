import pygame
import os
import sys
from pygame.locals import *
import time

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1920, 1080))
clock = pygame.time.Clock()
running = True
dt = 0

player_pos = pygame.Vector2(screen.get_width() / 7, screen.get_height() / 1.2)

from src.getSentenceHelper import get_sentence
level_words = get_sentence()
print(f'Challenge words: {level_words}')

from src.sttHelper import get_audio
user_words = get_audio()
print(f'User Guess: {user_words}')
last_word = user_words[-1]

sentence_init = 0
sentence = " ".join(level_words)

guess_color = "#FFFFFF" #Default white until comparisson logic runs

font_name = pygame.font.get_default_font()

def draw_text(surf, text, size, x, y, color=guess_color):
    font = pygame.font.Font(font_name, size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    text_rect.midtop = (x, y)
    surf.blit(text_surface, text_rect)


while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    bg = pygame.image.load(os.path.join('static', 'levels', 'SonicFrontiersLevelOne.png'))
    screen.fill("#000000")
    screen.blit(bg, (0,0))
    pygame.draw.circle(screen, "red", player_pos, 40)

    # Simply using inputs to verify my colors change text based on input. After I have the logic setup, I'll make it so the comparrison strings decide color
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos.y -= 300 * dt
        guess_color = "#00EE00"
        draw_text(screen, user_words[0], 48, (200 + (sentence_init * 20)), 70, guess_color)
    if keys[pygame.K_s]:
        player_pos.y += 300 * dt
        guess_color = "#EE0000"
        draw_text(screen, user_words[1], 48, (200 + (sentence_init * 20)), 70, guess_color)
    if keys[pygame.K_a]:
        player_pos.x -= 300 * dt
        guess_color = "#0000EE"
        draw_text(screen, user_words[2], 48, (200 + (sentence_init * 20)), 70, guess_color)
    if keys[pygame.K_d]:
        player_pos.x += 300 * dt
        guess_color = "#000000"
        draw_text(screen, user_words[3], 48, (200 + (sentence_init * 20)), 70, guess_color)

    for n in level_words:
        if sentence_init > user_words.index(last_word):
            sentence_init = 0 # reset the for loop at the end of each iteration to rerender text
        if level_words[sentence_init] == user_words[sentence_init]:
            guess_color = "#00FF00"
            draw_text(screen, level_words[sentence_init], 48, (200 + (sentence_init * 150)), 20, "#FFFFFF") # Challenge word
            draw_text(screen, user_words[sentence_init], 48, (200 + (sentence_init * 150)), 70, guess_color) # User's guess
            sentence_init = sentence_init + 1
        else:
            guess_color = "#FF0000"
            draw_text(screen, level_words[sentence_init], 48, (200 + (sentence_init * 150)), 20, "#FFFFFF") # Challenge word
            draw_text(screen, user_words[sentence_init], 48, (200 + (sentence_init * 150)), 70, guess_color) # User's guess
            sentence_init = sentence_init + 1

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()
