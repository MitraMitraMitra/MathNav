import os
import pygame
from utils import animations, constants, helpers, fonts, types, ui
import create_map
from evaluator import compile_safe_function

border_line_params = {
    "name": constants.TEXT_FIELD_LOADING_PAGE,
    "pos_x": 0.0,
    "pos_y": 0.94,
    "width_prop": 1,
    "height_prop": 0.005,
    "border_width_prop": 0.00,
    "border_color": constants.BLUE_COLOR,
    "border_radius_prop": 0.0,
    "color": constants.BLACK_COLOR,
}

input_field_params = {
    "name": constants.INPUT_FIELD_STAGE_1,
    "pos_x": 0.005,
    "pos_y": 0.95,
    "width_prop": 0.45,
    "height_prop": 0.045,
    "border_width_prop": 0.005,
    "border_color": constants.BLUE_COLOR,
    "border_radius_prop": 0.0,
    "color": constants.GRAY_COLOR,
    "text": types.Text("", fonts.small_font, "black", "CENTER"),
    "placeholder_text": types.Text(
        "enter function here",
        fonts.level_input_placeholder_font,
        constants.PLACEHOLDER_BLUE_COLOR,
        "CENTER",
    ),
}

error_message_field_params = {
    "name": constants.ERROR_MESSAGE_FIELD_STAGE_1,
    "pos_x": 0.48,
    "pos_y": 0.95,
    "width_prop": 0.35,
    "height_prop": 0.045,
    "border_width_prop": 0.001,
    "border_color": constants.WHITE_COLOR,
    "border_radius_prop": 0.0,
    "color": constants.WHITE_COLOR,
    "text": types.Text("", fonts.small_font, "red", "CENTER"),
}

go_button_params = {
    "name": constants.BUTTON_GO_GAME_LEVEL,
    "pos_x": 0.85,
    "pos_y": 0.94,
    "width_prop": 0.08,
    "height_prop": 0.065,
    "border_width_prop": 0.00,
    "border_color": constants.RED_COLOR,
    "border_radius_prop": 0.00,
    "color": constants.GREEN_COLOR,
    "text": types.Text("GO", fonts.small_font, "black", "CENTER"),
}

sublevel_indicator_field_params = {
    "name": constants.SUBLEVEL_INDICATOR_FIELD_STAGE_1,
    "pos_x": 0.93,
    "pos_y": 0.95,
    "width_prop": 0.07,
    "height_prop": 0.045,
    "border_width_prop": 0,
    "border_color": constants.WHITE_COLOR,
    "border_radius_prop": 0.0,
    "color": constants.WHITE_COLOR,
    "text": types.Text("1/3", fonts.medium_font, constants.DARK_GRAY_COLOR, "CENTER"),
}


class LevelPage(ui.Page):
    def __init__(self, screen, location):

        self.level_background_color = constants.WHITE_COLOR
        self.map_obstacles_color = constants.STAGE_1_OBSTACLES_COLOR
        self.level_location = location
        game_data = helpers.get_game_data()
        self.number_of_sublevels = game_data["unlocked_stages"][
            self.level_location.stage_number - 1
        ]["number_of_sublevels"]
        self.current_sublevel = 1
        """
        clickable = False
        pos_x = 0.02
        pos_y = 0.9
        width_prop = 0.5
        height_prop = 0.05
        border_radius_prop = 0.0
        """

        self.border_line = ui.UIelement(
            border_line_params["name"],
            screen,
            border_line_params["pos_x"],
            border_line_params["pos_y"],
            border_line_params["width_prop"],
            border_line_params["height_prop"],
            border_line_params["border_width_prop"],
            border_line_params["border_color"],
            border_line_params["border_radius_prop"],
            border_line_params["color"],
        )

        self.function_input_field = ui.InputField(
            input_field_params["name"],
            screen,
            input_field_params["pos_x"],
            input_field_params["pos_y"],
            input_field_params["width_prop"],
            input_field_params["height_prop"],
            input_field_params["border_width_prop"],
            input_field_params["border_color"],
            input_field_params["border_radius_prop"],
            input_field_params["color"],
            input_field_params["text"],
            input_field_params["placeholder_text"],
        )

        self.error_message_field = ui.UIelement(
            error_message_field_params["name"],
            screen,
            error_message_field_params["pos_x"],
            error_message_field_params["pos_y"],
            error_message_field_params["width_prop"],
            error_message_field_params["height_prop"],
            error_message_field_params["border_width_prop"],
            error_message_field_params["border_color"],
            error_message_field_params["border_radius_prop"],
            error_message_field_params["color"],
            error_message_field_params["text"],
        )

        self.go_button = ui.Button(
            go_button_params["name"],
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

        self.sublevel_indicator_field = ui.UIelement(
            sublevel_indicator_field_params["name"],
            screen,
            sublevel_indicator_field_params["pos_x"],
            sublevel_indicator_field_params["pos_y"],
            sublevel_indicator_field_params["width_prop"],
            sublevel_indicator_field_params["height_prop"],
            sublevel_indicator_field_params["border_width_prop"],
            sublevel_indicator_field_params["border_color"],
            sublevel_indicator_field_params["border_radius_prop"],
            sublevel_indicator_field_params["color"],
            sublevel_indicator_field_params["text"],
        )

        ui_elements = [
            self.function_input_field,
            self.error_message_field,
            self.go_button,
            self.sublevel_indicator_field,
            self.border_line,
        ]
        navigation_rules = []
        # level_background = helpers.get_image(constants.MENU_BACKGROUND_IMAGE)
        self.screen_width, self.screen_height = screen.get_width(), screen.get_height()
        # level_background = pygame.transform.scale(
        #    level_background, (screen_width, 0.92 * screen_height)
        # )
        self.higher_level_location = types.Location("LEVELS", 1, None, None)

        self.map = self._create_map(self.screen_width, int(0.94 * self.screen_height))
        self.initial_level_background = self.map.set_up_map()

        super().__init__(
            screen,
            self.level_background_color,
            self.level_location,
            ui_elements,
            navigation_rules,
            self.initial_level_background,
            self.higher_level_location,
        )

    def reload(self):
        """Reload the page data."""
        # Create a new background when the level is revisited.
        self.initial_level_background = self.map.set_up_map()
        self.background = self.initial_level_background
        # Clear the input field.
        self.function_input_field.show_placeholder()
        # Clear the error message field.
        self.error_message_field.update_text(self.error_message_field.blank_text)
        # Reset the sublevel number.
        self.current_sublevel = 1
        self.sublevel_indicator_field.update_text(
            "{}/{}".format(self.current_sublevel, self.number_of_sublevels)
        )

    def _create_map(self, screen_width, screen_height):
        number_of_triangles = 250
        ship_radius = constants.STAGE_1_SHIP_RADIUS
        min_width = 50
        max_width = 400
        colour = self.map_obstacles_color
        seed = 135
        # level_type = "linear"
        level_type = self.level_location.level
        # screen_width, screen_height = self.screen.get_width(), self.screen.get_height()
        map_size = (screen_width, screen_height)
        map = create_map.Map(
            ship_radius,
            number_of_triangles,
            map_size,
            level_type,
            min_width,
            max_width,
            colour,
            seed,
        )
        return map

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

    """
    def update(self):
        return types.PageTickResult(self.location, False)
        if self.clock % constants.TEXT_CURSOR_PERIOD == 0:
            if self.active_input_field != None:
                self.active_input_field.cursor_visible = (
                    not self.active_input_field.cursor_visible
                )
                return types.PageTickResult(self.location, True)
            return types.PageTickResult(self.location, False)
    """

    def update(self):
        if self.current_sublevel < self.number_of_sublevels:
            self.current_sublevel += 1
            self.sublevel_indicator_field.update_text(
                "{}/{}".format(self.current_sublevel, self.number_of_sublevels)
            )
            self.map = self._create_map(
                self.screen_width, int(0.94 * self.screen_height)
            )
            self.initial_level_background = self.map.set_up_map()
            return types.EventHandlingResult(self.location, True)

        else:
            return types.EventHandlingResult(self.higher_level_location, True)

    """
    def check_if_location_should_change(self):
        if self.current_sublevel == self.number_of_sublevels:
            self.location = self.higher_level_location
    """

    def handle_GO_button(self):
        function_text = self.function_input_field.text.text
        try:
            input_function = compile_safe_function(function_text)
            self.background = self.initial_level_background
            collision_point = self.map.check_for_collisions(
                input_function, self.map.ship_radius
            )
            self.background = self.map.draw_trajectory(
                input_function, constants.DRAW_MODE_ON_INITIAL
            )
            if collision_point is not None:
                raise types.CollisionError(collision_point, self.map.map_size[1])
            self.error_message_field.update_text(self.error_message_field.blank_text)

            spaceship_animation = animations.MoveSpaceship(
                self.background,
                constants.LIGHT_BLUE_COLOR,
                self.map.ship_radius,
                input_function,
                5,
            )

            if self.current_sublevel < self.number_of_sublevels:
                self.animation_currently_running = spaceship_animation

            else:
                fade_to_white_animation = self.animation_currently_running = (
                    animations.FadeToColorAnimation(
                        self.background, constants.WHITE_COLOR, 5
                    )
                )
                animation = animations.Animation(
                    [spaceship_animation, fade_to_white_animation]
                )
                self.animation_currently_running = animation

        except ValueError as e:
            error_message = str(e)
            new_text = types.Text(
                error_message,
                self.error_message_field.text.text_font,
                self.error_message_field.text.text_color,
                self.error_message_field.text.text_alignment,
            )
            self.error_message_field.update_text(new_text)
        except types.CollisionError as e:
            error_message = str(e)
            circle_radius = self.map.ship_radius
            self.background = self.map.draw_circle(
                e.collision_point,
                circle_radius,
                constants.COLOR_COLLISION_CIRCLE,
                constants.DRAW_MODE_ON_CURRENT,
            )

            # Check if the error message would fit in the error message field
            # with the current font.
            current_font = self.error_message_field.text.text_font
            if (
                helpers.get_text_dimensions(error_message, current_font)[0]
                > self.error_message_field.width
            ):
                new_text = types.Text(
                    error_message,
                    fonts.tiny_font,
                    self.error_message_field.text.text_color,
                    self.error_message_field.text.text_alignment,
                )
            else:
                new_text = types.Text(
                    error_message,
                    self.error_message_field.default_text_font,
                    self.error_message_field.text.text_color,
                    self.error_message_field.text.text_alignment,
                )

            self.error_message_field.update_text(new_text)
        return types.EventHandlingResult(self.location, True)

    def handle_event_BACKSPACE(self):
        current_text = self.active_input_field.text
        cursor_position_index = self.active_input_field.cursor_position_index
        if (
            len(current_text.text) > 0
            and current_text != self.active_input_field.placeholder_text
        ):
            new_text = types.Text(
                current_text.text[0:cursor_position_index]
                + current_text.text[cursor_position_index + 1 :],
                current_text.text_font,
                current_text.text_color,
                current_text.text_alignment,
            )
            if new_text.text == "":
                self.active_input_field.show_placeholder()
            else:
                self.active_input_field.update_text(new_text)
            self.active_input_field.cursor_position_index -= 1
            return types.EventHandlingResult(self.location, True)
        else:
            return types.EventHandlingResult(self.location, False)

    def handle_event_LEFT_RIGHT(self, event):
        current_text = self.active_input_field.text
        cursor_position_index = self.active_input_field.cursor_position_index
        if current_text == self.active_input_field.placeholder_text:
            return types.EventHandlingResult(self.location, False)
        if event.key == pygame.K_LEFT:
            if self.active_input_field.cursor_position_index > 0:
                self.active_input_field.cursor_position_index -= 1
                return types.EventHandlingResult(self.location, True)
        if event.key == pygame.K_RIGHT:
            length_of_current_text = len(self.active_input_field.text.text)
            if (
                self.active_input_field.cursor_position_index
                < length_of_current_text - 1
            ):
                self.active_input_field.cursor_position_index += 1
                return types.EventHandlingResult(self.location, True)
        return types.EventHandlingResult(self.location, False)

    def handle_event_OTHER_KEYS(self, event):
        character = event.unicode.lower()
        if character in constants.VALID_FORMULA_CHARACTERS:
            current_text = self.function_input_field.text
            if current_text == self.function_input_field.placeholder_text:
                new_text = types.Text(
                    character,
                    self.function_input_field.input_text.text_font,
                    self.function_input_field.input_text.text_color,
                    self.function_input_field.input_text.text_alignment,
                )
                self.function_input_field.cursor_visible = True
            else:
                cursor_position_index = self.active_input_field.cursor_position_index
                new_text = types.Text(
                    current_text.text[0 : cursor_position_index + 1]
                    + character
                    + current_text.text[cursor_position_index + 1 :],
                    current_text.text_font,
                    current_text.text_color,
                    current_text.text_alignment,
                )
            self.active_input_field.cursor_position_index += 1
            self.function_input_field.update_text(new_text)
            return types.EventHandlingResult(self.location, True)
        else:
            return types.EventHandlingResult(self.location, False)

    def handle_event(self, event, ui_element=None):
        if event.type == pygame.KEYDOWN:
            if self.active_input_field != None:
                # Check if RETURN key was pressed.
                if event.key == pygame.K_RETURN:
                    result = self.handle_GO_button()
                # Check if BACKSPACE key was pressed.
                elif event.key == pygame.K_BACKSPACE:
                    result = self.handle_event_BACKSPACE()
                # Check if LEFT ARROW / RIGHT ARROW key was pressed.
                elif event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
                    result = self.handle_event_LEFT_RIGHT(event)
                else:
                    result = self.handle_event_OTHER_KEYS(event)
                return result
            else:
                return types.EventHandlingResult(self.location, False)
        elif event.type == pygame.MOUSEBUTTONUP:
            # If we get here, it means a button has been clicked.

            # Check if GO button has been clicked.
            if (
                ui_element.text is not None
                and ui_element.name == constants.BUTTON_GO_GAME_LEVEL
            ):
                result = self.handle_GO_button()
                return result
            else:
                return types.EventHandlingResult(self.location, False)

        else:
            return types.EventHandlingResult(self.location, False)
            # if ui_element.text
