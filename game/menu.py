import os
import pygame
from utils import ui
from utils import helpers


def events_handler(events):
    # print("Yes!")
    return "MENU"


screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
color_black = (0, 0, 0)
color_white = (255, 255, 255)
color_dark = (237, 237, 237)
color_blue = (0, 0, 255)
background = helpers.get_background()

menu_page = ui.Page(
    screen,
    color_white,
    events_handler,
    background,
)

pygame.init()
small_font = pygame.font.SysFont("Roboto", 30)

PLAY = ui.Text("PLAY", small_font, "black")
QUIT = ui.Text("QUIT", small_font, "black")

play_button = ui.Button(
    screen, 0.4, 0.425, 0.15, 0.1, 0.1, color_dark, PLAY, 0.05, color_blue
)
quit_button = ui.Button(
    screen, 0.4, 0.575, 0.15, 0.1, 0.1, color_dark, QUIT, 0.05, color_blue
)
ui_elements = [play_button, quit_button]

menu_page = ui.Page(screen, color_white, ui_elements, events_handler, background)

# class MenuPage(ui.Page):
#    def __init__(self, screen, color, background=None):
#        super().__init__(screen, color, background)

"""

    def handle_events(events):
        for event in events:
             if event.type == pygame.MOUSEBUTTONUP:
                mouse = pygame.mouse.get_pos()

                if backButton.has_mouse_on_it(mouse[0], mouse[1]):
                    location = "LEVELS"

                if LevelLinear.has_mouse_on_it(mouse[0], mouse[1]):
                    location = "GAME"
"""

"""
def set_up():

    # Fill the background with white

    # Draw the background
    screen.blit(background, (0, 0))

    # Update the display
    # pygame.display.flip()

    # backgroundLevelsButton.set_color(light_blue)
    levels_button.set_color(colorDark)
    levels_button.display_text()

    # backgroundQuitButton.set_color(light_blue)
    quitButton.set_color(colorDark)
    quitButton.display_text()

    # checking for events
    for event in pygame.event.get():
        # checking if the mouse button was released
        if event.type == pygame.MOUSEBUTTONUP:
            mouse = pygame.mouse.get_pos()

            if levels_button.has_mouse_on_it(mouse[0], mouse[1]):
                location = "LEVELS"

            if quitButton.has_mouse_on_it(mouse[0], mouse[1]):
                running = False

        if event.type == pygame.VIDEORESIZE:
            screen = pygame.display.set_mode([event.w, event.h], pygame.RESIZABLE)
            width, height = screen.get_width(), screen.get_height()
            print(width, height)
        if event.type == pygame.QUIT:
            running = False


# Draw a solid blue circle in the center
# pygame.draw.circle(screen, (0, 0, 255), (250, 250), 75)

# stores the (x,y) coordinates into
# the variable as a tuple
mouse = pygame.mouse.get_pos()

# if mouse is hovered on a button it
# changes to lighter shade
if levels_button.has_mouse_on_it(mouse[0], mouse[1]):
    backgroundLevelsButton.set_color(dark_blue)
    levels_button.set_color(colorLight)
    levels_button.display_text()

if quitButton.has_mouse_on_it(mouse[0], mouse[1]):
    backgroundQuitButton.set_color(dark_blue)
    quitButton.set_color(colorLight)
    quitButton.display_text()

# Flip the display
# pygame.display.flip()
pygame.display.update()
"""
