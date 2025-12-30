import os
import pygame
from utils import helpers, types, ui, fonts, constants


# level_font = pygame.font.SysFont("Roboto", 60)
color_white = (255, 255, 255)
color_blue = (0, 0, 255)
# screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)


class LevelsPage(ui.Page):
    def __init__(self, screen, location):
        game_data = helpers.get_game_data()
        stage = [
            stage
            for stage in game_data["unlocked_stages"]
            if stage["stage_number"] == location.stage_number
        ][0]
        unlocked_levels = stage["unlocked_levels"]
        ui_elements = []
        navigation_rules = []
        for level_index in range(0, len(unlocked_levels)):
            level_button_text = types.Text(
                unlocked_levels[level_index].upper(),
                fonts.level_font,
                "black",
                "CENTER",
            )
            level_fraction = 1 / len(unlocked_levels)
            pos_x = 0
            pos_y = level_index * level_fraction
            border_width_prop = 0
            border_color = constants.LIGHT_GRAY
            fill_color = constants.LIGHT_GRAY
            name = constants.GENERATED + "_" + level_button_text.text.upper()
            level_button = ui.Button(
                name,
                screen,
                pos_x,
                pos_y,
                1,
                level_fraction,
                border_width_prop,
                border_color,
                0.0,
                fill_color,
                level_button_text,
                constants.BLUE_HIGHLIGHT,
            )
            ui_elements.append(level_button)
            level_location = types.Location(
                "GAME_LEVEL", location.stage_number, unlocked_levels[level_index], None
            )
            loading_location = types.Location("LOADING", None, None, level_location)
            navigation_rules.append(
                types.NavigationRule(level_button, loading_location)
            )

        super().__init__(
            screen,
            color_white,
            location,
            ui_elements,
            navigation_rules,
            higher_level_location=constants.STAGES_LOCATION,
        )


"""
def create_levels_page(screen, location):
    game_data = helpers.get_game_data()
    stage = [
        stage
        for stage in game_data["unlocked_stages"]
        if stage["stage_number"] == location.stage_number
    ][0]
    unlocked_levels = stage["unlocked_levels"]
    levels_buttons = []
    navigation_rules = []
    for level_index in range(0, len(unlocked_levels)):
        level_button_font = types.Text(
            unlocked_levels[level_index].upper(), fonts.level_font, "black"
        )
        level_fraction = 1 / len(unlocked_levels)
        pos_x = 0
        pos_y = level_index * level_fraction
        level_button = ui.Button(
            screen,
            pos_x,
            pos_y,
            1,
            level_fraction,
            0.0,
            color_dark,
            level_button_font,
            0.05,
            color_blue,
        )
        levels_buttons.append(level_button)

        menu_location = types.Location("MENU", None, None)
        stages_location = types.Location("STAGES", None, None)
        navigation_rules.append(types.NavigationRule(level_button, menu_location))
    levels_page = ui.Page(
        screen,
        color_white,
        location,
        levels_buttons,
        navigation_rules,
        stages_location,
    )
    return levels_page
"""

"""
    def events_handler(events, location):
        for event in events:
            if event.type == pygame.MOUSEBUTTONUP:
                mouse = pygame.mouse.get_pos()
                for button in 
                if linear_button.has_mouse_on_it(mouse[0], mouse[1]):
                    return types.Location("MENU", None, None)
        return types.Location("LEVELS", location.stage_number, None)
"""

'''
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
color_black = (0, 0, 0)
color_white = (255, 255, 255)
color_dark = (237, 237, 237)
color_blue = (0, 0, 255)

pygame.init()
small_font = pygame.font.SysFont("Roboto", 30)
level_font = pygame.font.SysFont("Roboto", 60)


LINEAR = types.Text("LINEAR", level_font, "black")
POLYNOMIAL = types.Text("POLYNOMIAL", level_font, "black")

# screen, 0.05, 0.05, 0.3, 0.3, 0.1, "LINEAR", level_thumbnail_font, dark_blue

linear_button = ui.Button(
    screen, 0.05, 0.05, 0.3, 0.3, 0.0, color_dark, LINEAR, 0.05, color_blue
)
# polynomial_button = ui.Button(
#    screen, 0.4, 0.575, 0.15, 0.1, 0.1, color_dark, POLYNOMIAL, 0.05, color_blue
# )
ui_elements = [linear_button]  # , polynomial_button]

levels_page = ui.Page(screen, color_white, ui_elements, events_handler)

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
'''
