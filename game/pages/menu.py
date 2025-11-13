import os
import pygame
from utils import types, ui, fonts, constants

"""
def events_handler(events):
    for event in events:
        if event.type == pygame.MOUSEBUTTONUP:
            mouse = pygame.mouse.get_pos()
            if play_button.has_mouse_on_it(mouse[0], mouse[1]):
                return "STAGES"
            if quit_button.has_mouse_on_it(mouse[0], mouse[1]):
                return "QUIT"
    return "MENU"
"""

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
color_black = (0, 0, 0)
color_white = (255, 255, 255)
color_dark = (237, 237, 237)
color_blue = (0, 0, 255)

"""
menu_page = ui.Page(
    screen,
    color_white,
    events_handler,
    background,
)
"""
# pygame.init()
# small_font = pygame.font.SysFont("Roboto", 30)

PLAY = types.Text("PLAY", fonts.small_font, "black", "CENTER")
QUIT = types.Text("QUIT", fonts.small_font, "black", "CENTER")


class MenuPage(ui.Page):
    def __init__(self, screen, background):
        play_button = ui.Button(
            constants.BUTTON_PLAY,
            screen,
            0.4,
            0.425,
            0.15,
            0.1,
            0,
            color_dark,
            0.0,
            color_dark,
            PLAY,
            constants.BLUE_HIGHLIGHT,
        )
        quit_button = ui.Button(
            constants.BUTTON_QUIT,
            screen,
            0.4,
            0.575,
            0.15,
            0.1,
            0,
            color_dark,
            0.0,
            color_dark,
            QUIT,
            constants.BLUE_HIGHLIGHT,
        )
        ui_elements = [play_button, quit_button]
        # stages_location = types.Location("STAGES", None, None)
        # quit_location = types.Location("QUIT", None, None)
        navigation_rules = [
            types.NavigationRule(play_button, constants.STAGES_LOCATION),
            types.NavigationRule(quit_button, constants.QUIT_LOCATION),
        ]

        # menu_location = types.Location("MENU", None, None)
        # menu_page = ui.Page(
        #    screen, color_white, menu_location, ui_elements, navigation_rules
        # )
        super().__init__(
            screen,
            color_white,
            constants.MENU_LOCATION,
            ui_elements,
            navigation_rules,
            background,
        )


"""   
def create_menu_page():
    play_button = ui.Button(
        screen, 0.4, 0.425, 0.15, 0.1, 0.0, color_dark, PLAY, 0.05, color_blue
    )
    quit_button = ui.Button(
        screen, 0.4, 0.575, 0.15, 0.1, 0.0, color_dark, QUIT, 0.05, color_blue
    )
    ui_elements = [play_button, quit_button]
    stages_location = types.Location("STAGES", None, None)
    quit_location = types.Location("QUIT", None, None)
    navigation_rules = [
        types.NavigationRule(play_button, stages_location),
        types.NavigationRule(quit_button, quit_location),
    ]

    menu_location = types.Location("MENU", None, None)
    menu_page = ui.Page(
        screen, color_white, menu_location, ui_elements, navigation_rules
    )
    return menu_page
"""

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
