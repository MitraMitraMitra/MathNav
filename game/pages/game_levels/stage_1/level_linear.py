import os
import pygame
from utils import helpers, types, ui, fonts, constants
import create_map

input_field_params = {
    "clickable": False,
    "pos_x": 0.03,
    "pos_y": 0.95,
    "width_prop": 0.45,
    "height_prop": 0.04,
    "border_width_prop": 0.01,
    "border_color": constants.BLUE_COLOR,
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
    def __init__(self, screen, location):

        level_color = constants.WHITE_COLOR
        self.level_location = location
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
        # level_background = helpers.get_image(constants.MENU_BACKGROUND_IMAGE)
        screen_width, screen_height = screen.get_width(), screen.get_height()
        # level_background = pygame.transform.scale(
        #    level_background, (screen_width, 0.92 * screen_height)
        # )
        higher_level_location = types.Location("LEVELS", 1, None, None)

        level_background = self._create_map(screen_width, int(0.92 * screen_height))

        super().__init__(
            screen,
            level_color,
            self.level_location,
            ui_elements,
            navigation_rules,
            level_background,
            higher_level_location,
        )

    def refresh(self):
        screen_width, screen_height = self.screen.get_width(), self.screen.get_height()
        level_background = self._create_map(screen_width, int(0.92 * screen_height))
        self.background = level_background

    def _create_map(self, screen_width, screen_height):
        number_of_triangles = 250
        ship_radius = 15
        min_width = 50
        max_width = 400
        colour = (160, 100, 20)
        seed = 135
        # level_type = "linear"
        level_type = self.level_location.level
        # screen_width, screen_height = self.screen.get_width(), self.screen.get_height()
        map_size = (screen_width, screen_height)

        img = create_map.set_up_level(
            ship_radius,
            number_of_triangles,
            map_size,
            level_type,
            min_width,
            max_width,
            colour,
            seed,
        )

        # img.save("IMAGE.PNG")
        mode = img.mode
        size = img.size
        data = img.tobytes()

        # Make a pygame surface from it
        level_background = pygame.image.fromstring(data, size, mode)
        # img.show()

        return level_background

    """
    def _create_map(self):
        ship_radius = 30
        number_of_triangles = 550
        map_size = (get_monitors()[0].width, get_monitors()[0].height)
        img = Image.new("RGB", (map_size[0], map_size[1]), "white")
        print(map_size[0], map_size[1])
        pixels = img.load()
        d = ImageDraw.Draw(img)

        ship_radius = 15
        min_width = 50
        max_width = 400
        colour = (160, 100, 20)
        seed = 100

        triangles = generate_triangles(
            map_size,
            f,
            min_width,
            max_width,
            ship_radius,
            number_of_triangles,
            colour,
            seed,
        )
        print("CREATED " + str(len(triangles)) + " TRIANGLES")

        for triangle in triangles:
            draw_triangle(d, triangle)

        for x in range(0, map_size[0]):
            y = int(map_size[1] / 2 - f(x))
            if 0 < y and y < map_size[1]:
                pixels[x, int(map_size[1] / 2 - f(x))] = (0, 0, 0)

        img.show()
    """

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
