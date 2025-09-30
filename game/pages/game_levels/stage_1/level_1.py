import os
import pygame
from utils import helpers, types, ui, fonts, constants

input_field_params = {
    "clickable": False,
    "pos_x": 0.03,
    "pos_y": 0.95,
    "width_prop": 0.45,
    "height_prop": 0.04,
    "border_width_prop": 0.01,
    "border_color": constants.RED_COLOR,
    "border_radius_prop": 0.0,
    "color": constants.GRAY_COLOR,
    "text": types.Text("", fonts.small_font, "black", "LEFT"),
}

go_button_params = {
    "clickable": True,
    "pos_x": 0.5,
    "pos_y": 0.93,
    "width_prop": 0.08,
    "height_prop": 0.05,
    "border_width_prop": 0.00,
    "border_color": constants.RED_COLOR,
    "border_radius_prop": 0.0035,
    "color": constants.LIGHT_GREEN_COLOR,
    "text": types.Text("GO", fonts.small_font, "black", "CENTER"),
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

        self.function_input_field = ui.UIelement(
            screen,
            input_field_params["clickable"],
            input_field_params["pos_x"],
            input_field_params["pos_y"],
            input_field_params["width_prop"],
            input_field_params["height_prop"],
            input_field_params["border_width_prop"],
            input_field_params["border_color"],
            input_field_params["border_radius_prop"],
            input_field_params["color"],
            input_field_params["text"],
        )

        self.go_button = ui.Button(
            screen,
            go_button_params["pos_x"],
            go_button_params["pos_y"],
            go_button_params["width_prop"],
            go_button_params["height_prop"],
            go_button_params["border_width_prop"],
            go_button_params["border_color"],
            go_button_params["border_radius_prop"],
            go_button_params["color"],
            go_button_params["text"],
        )

        ui_elements = [self.function_input_field, self.go_button]
        navigation_rules = []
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

    def handle_event(self, event, ui_element=None):
        if event.type == pygame.KEYDOWN:
            if getattr(event, "unicode", ""):
                ch = event.unicode.lower()
                if ch in constants.VALID_FORMULA_CHARACTERS:
                    self.function_input_field.update_text(
                        self.function_input_field.text + ch
                    )
            if event.key == pygame.K_BACKSPACE:
                if len(self.function_input_field.text) > 0:
                    self.function_input_field.update_text(
                        self.function_input_field.text[0:-1]
                    )
