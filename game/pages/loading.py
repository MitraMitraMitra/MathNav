from utils import types, ui, fonts, constants

color_white = (255, 255, 255)
color_dark = (237, 237, 237)
color_blue = (0, 0, 255)


class LoadingPage(ui.Page):
    def __init__(self, screen, location):
        self.mouse_is_visible = False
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
            self.mouse_is_visible,
            color_white,
            self.new_location,
            ui_elements,
            navigation_rules,
        )

    def handle_event(self, event, ui_element=None):
        if self.new_location:
            print("ABOUT TO RETURN THE LOCATION ", self.new_location)
            return types.EventHandlingResult(self.location, True)
