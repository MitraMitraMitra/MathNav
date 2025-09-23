import os
import pygame
from utils import helpers, types, ui, fonts, constants


# level_font = pygame.font.SysFont("Roboto", 60)
# color_white = (255, 255, 255)
# color_blue = (0, 0, 255)
# screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

input_field_background_params = {
    "clickable": False,
    "pos_x": 0.025,
    "pos_y": 0.94,
    "width_prop": 0.46,
    "height_prop": 0.06,
    "border_radius_prop": 0.0,
    "color": constants.DARKBLUE_COLOR,
}

input_field_params = {
    "clickable": False,
    "pos_x": 0.03,
    "pos_y": 0.95,
    "width_prop": 0.45,
    "height_prop": 0.04,
    "border_radius_prop": 0.0,
    "color": constants.GRAY_COLOR,
}


class LevelPage(ui.Page):
    def __init__(self, screen):

        level_color = constants.WHITE_COLOR
        level_location = types.Location("GAME_LEVEL", 1, 1)
        clickable = False
        pos_x = 0.02
        pos_y = 0.9
        width_prop = 0.5
        height_prop = 0.05
        border_radius_prop = 0.0
        """
        function_input_field = ui.UIelement(
            screen,
            clickable,
            pos_x,
            pos_y,
            width_prop,
            height_prop,
            border_radius_prop,
            constants.DARKBLUE_COLOR,
        )
        """

        function_input_field_background = ui.UIelement(
            screen,
            input_field_background_params["clickable"],
            input_field_background_params["pos_x"],
            input_field_background_params["pos_y"],
            input_field_background_params["width_prop"],
            input_field_background_params["height_prop"],
            input_field_background_params["border_radius_prop"],
            input_field_background_params["color"],
        )

        function_input_field = ui.UIelement(
            screen,
            input_field_params["clickable"],
            input_field_params["pos_x"],
            input_field_params["pos_y"],
            input_field_params["width_prop"],
            input_field_params["height_prop"],
            input_field_params["border_radius_prop"],
            input_field_params["color"],
        )

        ui_elements = [function_input_field_background, function_input_field]
        navigation_rules = []
        # background = None
        level_background = helpers.get_image(constants.MENU_BACKGROUND_IMAGE)
        screen_width, screen_height = screen.get_width(), screen.get_height()
        level_background = pygame.transform.scale(
            level_background, (screen_width, 0.92 * screen_height)
        )
        higher_level_location = types.Location("LEVELS", 1, None)

        super().__init__(
            screen,
            level_color,
            level_location,
            ui_elements,
            navigation_rules,
            level_background,
            higher_level_location,
        )

    def handle_event(self, event, ui_element):
        pass


# level1 = "level 1"
# level_page = "stage 1 level 1"
