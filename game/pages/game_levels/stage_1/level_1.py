import os
import pygame
from utils import helpers, types, ui, fonts, constants


# level_font = pygame.font.SysFont("Roboto", 60)
# color_white = (255, 255, 255)
# color_blue = (0, 0, 255)
# screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)


class LevelPage(ui.Page):
    def __init__(self, screen):

        level_color = constants.WHITE_COLOR
        level_location = types.Location("GAME_LEVEL", 1, 1)
        pos_x = 0
        pos_y = 0.2
        function_input_field = ui.UIelement(
            screen,
            pos_x,
            pos_y,
            0.1,
            0.1,
            0.0,
            constants.DARKBLUE_COLOR,
        )

        ui_elements = [function_input_field]
        navigation_rules = []
        background = None
        higher_level_location = types.Location("LEVELS", 1, None)

        super().__init__(
            screen,
            level_color,
            level_location,
            ui_elements,
            navigation_rules,
            background,
            higher_level_location,
        )

    def handle_event(self, event, ui_element):
        pass


# level1 = "level 1"
# level_page = "stage 1 level 1"
