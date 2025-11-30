import os
import pygame
from utils import helpers, types, ui, fonts, constants


# level_font = pygame.font.SysFont("Roboto", 60)
color_white = (255, 255, 255)
color_dark = (237, 237, 237)
color_blue = (0, 0, 255)
# screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

loading_text_params = {
    "name": constants.TEXT_FIELD_LOADING_PAGE,
    "pos_x": 0.4,
    "pos_y": 0.4,
    "width_prop": 0.45,
    "height_prop": 0.04,
    "border_width_prop": 0.01,
    "border_color": constants.BLUE_COLOR,
    "border_radius_prop": 0.0,
    "color": constants.GRAY_COLOR,
    "text": types.Text("LOADING...", fonts.small_font, "black", "LEFT"),
}


class LoadingPage(ui.Page):
    def __init__(self, screen, location):
        print("FOR THE LOADING PAGE, LOCATION IS ", location)
        self.loading_text = ui.UIelement(
            loading_text_params["name"],
            screen,
            loading_text_params["pos_x"],
            loading_text_params["pos_y"],
            loading_text_params["width_prop"],
            loading_text_params["height_prop"],
            loading_text_params["border_width_prop"],
            loading_text_params["border_color"],
            loading_text_params["border_radius_prop"],
            loading_text_params["color"],
            loading_text_params["text"],
        )

        self.new_location = location.new_location
        ui_elements = [self.loading_text]
        navigation_rules = []
        super().__init__(
            screen,
            color_white,
            self.new_location,
            ui_elements,
            navigation_rules,
        )

    def handle_event(self, event, ui_element=None):
        if self.new_location:
            print("ABOUT TO RETURN THE LOCATION ", self.new_location)
            return types.EventHandlingResult(self.location, True)
