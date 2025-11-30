import os
import pygame
from utils import helpers, types, ui, fonts, constants

"""
def events_handler(events):
    for event in events:
        if event.type == pygame.MOUSEBUTTONUP:
            mouse = pygame.mouse.get_pos()
            for stage_button in stages_buttons:
                if stage_button.has_mouse_on_it(mouse[0], mouse[1]):
                    return "MENU"
    return "STAGES"
"""

# screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
color_black = (0, 0, 0)
color_white = (255, 255, 255)
color_dark = (237, 237, 237)
color_blue = (0, 0, 255)

# pygame.init()
# small_font = pygame.font.SysFont("Roboto", 30)
# level_font = pygame.font.SysFont("Roboto", 60)


class StagesPage(ui.Page):
    def __init__(self, screen):
        game_data = helpers.get_game_data()
        unlocked_stages = game_data["unlocked_stages"]
        ui_elements = []
        navigation_rules = []
        for unlocked_stage in unlocked_stages:
            stage_number = unlocked_stage["stage_number"]
            stage_number_fraction = 1 / len(unlocked_stages)
            stage_button_text = types.Text(
                "STAGE {}".format(stage_number), fonts.stage_font, "black", "CENTER"
            )
            pos_x = 0
            pos_y = (stage_number - 1) * stage_number_fraction
            name = constants.GENERATED + "_" + stage_button_text.text.upper()
            stage_button = ui.Button(
                name,
                screen,
                pos_x,
                pos_y,
                1,
                stage_number_fraction,
                0,
                color_dark,
                0.0,
                color_dark,
                stage_button_text,
                constants.BLUE_HIGHLIGHT,
            )
            ui_elements.append(stage_button)
            levels_location = types.Location("LEVELS", stage_number, None, None)
            navigation_rules.append(types.NavigationRule(stage_button, levels_location))

        super().__init__(
            screen,
            color_white,
            constants.STAGES_LOCATION,
            ui_elements,
            navigation_rules,
            higher_level_location=constants.MENU_LOCATION,
        )


'''
def create_stages_page(screen):
    # screen_width, screen_height = screen.get_size()[0], screen.get_size()[1]
    game_data = helpers.get_game_data()
    unlocked_stages = game_data["unlocked_stages"]
    stages_buttons = []
    navigation_rules = []
    for unlocked_stage in unlocked_stages:
        stage_number = unlocked_stage["stage_number"]
        stage_number_fraction = 1 / len(unlocked_stages)
        stage_button_font = types.Text(
            "STAGE {}".format(stage_number), fonts.stage_font, "black"
        )
        pos_x = 0
        pos_y = (stage_number - 1) * stage_number_fraction
        stage_button = ui.Button(
            screen,
            pos_x,
            pos_y,
            1,
            stage_number_fraction,
            0.0,
            color_dark,
            stage_button_font,
            0.05,
            color_blue,
        )
        stages_buttons.append(stage_button)
        levels_location = types.Location("LEVELS", stage_number, None)
        navigation_rules.append(types.NavigationRule(stage_button, levels_location))

    """
    BACK = types.Text("BACK", small_font, "black")
    back_button = ui.Button(
        screen,
        0.1,
        0.1,
        1,
        0.1,
        0.0,
        color_dark,
        BACK,
        0.05,
        color_blue,
    )
    """

    ui_elements = stages_buttons  # + [back_button]

    menu_location = types.Location("MENU", None, None)
    # navigation_rules.append(types.NavigationRule(back_button, menu_location))
    stages_location = types.Location("STAGES", None, None)
    stages_page = ui.Page(
        screen,
        color_white,
        stages_location,
        ui_elements,
        navigation_rules,
        menu_location,
    )

    return stages_page
'''

# LINEAR = types.Text("LINEAR", level_font, "black")
# POLYNOMIAL = types.Text("POLYNOMIAL", level_font, "black")

# screen, 0.05, 0.05, 0.3, 0.3, 0.1, "LINEAR", level_thumbnail_font, dark_blue

# linear_button = ui.Button(
#    screen, 0.05, 0.05, 0.3, 0.3, 0.1, color_dark, LINEAR, 0.05, color_blue
# )
# polynomial_button = ui.Button(
#    screen, 0.4, 0.575, 0.15, 0.1, 0.1, color_dark, POLYNOMIAL, 0.05, color_blue
# )
# ui_elements = [linear_button]  # , polynomial_button]
# print("there are " + str(len(stages_buttons)) + " buttons")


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
