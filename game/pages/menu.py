import pygame
from utils import types, ui, fonts, constants

color_black = (0, 0, 0)
color_white = (255, 255, 255)
color_dark = (237, 237, 237)
color_blue = (0, 0, 255)


class MenuPage(ui.Page):
    def __init__(self, screen, background):

        self.mouse_is_visible = True

        PLAY = types.Text("PLAY", fonts.small_font, "black", "CENTER")
        QUIT = types.Text("QUIT", fonts.small_font, "black", "CENTER")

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
        navigation_rules = [
            types.NavigationRule(play_button, constants.STAGES_LOCATION),
            types.NavigationRule(quit_button, constants.QUIT_LOCATION),
        ]

        super().__init__(
            screen,
            self.mouse_is_visible,
            color_white,
            constants.MENU_LOCATION,
            ui_elements,
            navigation_rules,
            background,
        )
