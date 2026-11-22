import pygame
from utils import animations, constants, helpers, fonts, types, ui
import create_map
from evaluator import compile_safe_function
from PIL import ImageDraw
from ..level import Level
import sympy as sp


class Stage3Level(Level):
    def __init__(self, screen, location):

        self.screen_width, self.screen_height = screen.get_width(), screen.get_height()
        aspect_ratio = self.screen_width / self.screen_height

        self.points_field_params = {
            "name": constants.POINTS_FIELD,
            "pos_x": 0.005 * 1 / aspect_ratio,
            "pos_y": 0.915 - 0.05,
            "width_prop": 0.95 - 2 * 0.005 * 1 / aspect_ratio,
            "height_prop": 0.025,
            "border_width_prop": 0.005,
            "border_color": constants.BLACK_COLOR,
            "border_radius_prop": 0.0,
            "color": constants.GRAY_COLOR,
            "text": types.Text("", fonts.small_font, "red", "CENTER"),
            "placeholder_text": types.Text(
                "click anywhere on the map to store points",
                fonts.level_input_placeholder_font,
                constants.POINTS_FIELD_PLACEHOLDER_BLUE_COLOR,
                "CENTER",
            ),
        }

        self.input_field_params = {
            "name": constants.FUNCTION_INPUT_FIELD,
            "pos_x": 0.005 * 1 / aspect_ratio,
            "pos_y": 0.95 - 0.05,
            "width_prop": 1 - 0.005 * 1 / aspect_ratio,
            "height_prop": 0.045,
            "border_width_prop": 0.005,
            "border_color": constants.BLUE_COLOR,
            "border_radius_prop": 0.0,
            "color": constants.GRAY_COLOR,
            "text": types.Text("", fonts.small_font, "black", "CENTER"),
            "placeholder_text": types.Text(
                "enter function, then press ENTER",
                fonts.level_input_placeholder_font,
                constants.FUNCTION_INPUT_FIELD_PLACEHOLDER_BLUE_COLOR,
                "CENTER",
            ),
        }

        self.integral_input_field_params = {
            "name": constants.FUNCTION_INPUT_FIELD,
            "pos_x": 0.005 * 1 / aspect_ratio,
            "pos_y": 0.95,
            "width_prop": 1 - 0.005 * 1 / aspect_ratio,
            "height_prop": 0.045,
            "border_width_prop": 0.005,
            "border_color": constants.BLUE_COLOR,
            "border_radius_prop": 0.0,
            "color": constants.GRAY_COLOR,
            "text": types.Text("", fonts.small_font, "black", "CENTER"),
            "placeholder_text": types.Text(
                "enter function, then press ENTER",
                fonts.level_input_placeholder_font,
                constants.FUNCTION_INPUT_FIELD_PLACEHOLDER_BLUE_COLOR,
                "CENTER",
            ),
        }

        self.error_message_field_params = {
            "name": constants.ERROR_MESSAGE_FIELD,
            "pos_x": 0.005 * 1 / aspect_ratio,
            "pos_y": 0.95 - 0.05,
            "width_prop": 1 - 0.005 * 1 / aspect_ratio,
            "height_prop": 0.045,
            "border_width_prop": 0.005,
            "border_color": constants.RED_COLOR,
            "border_radius_prop": 0.0,
            "color": constants.GRAY_COLOR,
            "text": types.Text("", fonts.small_font, "red", "CENTER"),
        }

        self.sublevel_indicator_field_params = {
            "name": constants.SUBLEVEL_INDICATOR_FIELD,
            "pos_x": 0.95,  # + 0.005 * 1 / aspect_ratio,
            "pos_y": 0.915 - 0.05,
            "width_prop": 1 - 0.95 - 0.005 * 1 / aspect_ratio,
            "height_prop": 0.025,
            "border_width_prop": 0.005,
            "border_color": constants.BLACK_COLOR,
            "border_radius_prop": 0.0,
            "color": constants.GRAY_COLOR,
            "text": types.Text(
                "1/3", fonts.small_font, constants.BLACK_COLOR, "CENTER"
            ),
        }

        self.function_input_field = ui.InputField(
            self.input_field_params["name"],
            screen,
            self.input_field_params["pos_x"],
            self.input_field_params["pos_y"],
            self.input_field_params["width_prop"],
            self.input_field_params["height_prop"],
            self.input_field_params["border_width_prop"],
            self.input_field_params["border_color"],
            self.input_field_params["border_radius_prop"],
            self.input_field_params["color"],
            self.input_field_params["text"],
            self.input_field_params["placeholder_text"],
        )

        self.integral_input_field = ui.InputField(
            self.integral_input_field_params["name"],
            screen,
            self.integral_input_field_params["pos_x"],
            self.integral_input_field_params["pos_y"],
            self.integral_input_field_params["width_prop"],
            self.integral_input_field_params["height_prop"],
            self.integral_input_field_params["border_width_prop"],
            self.integral_input_field_params["border_color"],
            self.integral_input_field_params["border_radius_prop"],
            self.integral_input_field_params["color"],
            self.integral_input_field_params["text"],
            self.integral_input_field_params["placeholder_text"],
        )

        self.error_message_field = ui.UIelement(
            self.error_message_field_params["name"],
            screen,
            self.error_message_field_params["pos_x"],
            self.error_message_field_params["pos_y"],
            self.error_message_field_params["width_prop"],
            self.error_message_field_params["height_prop"],
            self.error_message_field_params["border_width_prop"],
            self.error_message_field_params["border_color"],
            self.error_message_field_params["border_radius_prop"],
            self.error_message_field_params["color"],
            self.error_message_field_params["text"],
        )

        self.points_field = ui.InputField(
            self.points_field_params["name"],
            screen,
            self.points_field_params["pos_x"],
            self.points_field_params["pos_y"],
            self.points_field_params["width_prop"],
            self.points_field_params["height_prop"],
            self.points_field_params["border_width_prop"],
            self.points_field_params["border_color"],
            self.points_field_params["border_radius_prop"],
            self.points_field_params["color"],
            self.points_field_params["text"],
            self.points_field_params["placeholder_text"],
        )

        self.sublevel_indicator_field = ui.UIelement(
            self.sublevel_indicator_field_params["name"],
            screen,
            self.sublevel_indicator_field_params["pos_x"],
            self.sublevel_indicator_field_params["pos_y"],
            self.sublevel_indicator_field_params["width_prop"],
            self.sublevel_indicator_field_params["height_prop"],
            self.sublevel_indicator_field_params["border_width_prop"],
            self.sublevel_indicator_field_params["border_color"],
            self.sublevel_indicator_field_params["border_radius_prop"],
            self.sublevel_indicator_field_params["color"],
            self.sublevel_indicator_field_params["text"],
        )

        ui_elements = [
            self.points_field,
            self.error_message_field,
            self.sublevel_indicator_field,
            self.integral_input_field,
            self.function_input_field,
        ]

        self.function_part_passed = False

        self.screen = screen
        self.location = location
        super().__init__(
            self.screen,
            self.location,
            ui_elements,
        )

    def finish_sublevel(self, input_function):
        spaceship_animation = animations.FlyingSpaceship(
            self.background,
            constants.LIGHT_BLUE_COLOR,
            self.map.ship_radius,
            input_function,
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

        new_ui_elements = [
            self.points_field,
            self.error_message_field,
            self.sublevel_indicator_field,
            self.function_input_field,
            self.integral_input_field,
        ]
        super().__init__(
            self.screen,
            self.location,
            new_ui_elements,
        )

    def handle_event_ENTER_KEY(self):
        try:
            function_text = self.function_input_field.text.text
            input_function = compile_safe_function(function_text)
            if self.function_part_passed:
                input_integral = self.integral_input_field.text.text
                x = sp.Symbol("x")
                f = sp.sympify(function_text)
                correct_integral = sp.integrate(f, (x, 0, self.map_dimensions.width))
                if float(input_integral) != float(correct_integral):
                    raise ValueError(
                        f"INPUT INTEGRAL ({input_integral}) TOO FAR FROM CORRECT VALUE ({correct_integral})"
                    )
                self.finish_sublevel(input_function)
            else:
                self.background = self.initial_level_background
                collision_point = self.map.check_for_collisions(
                    input_function, self.map.ship_radius
                )
                self.background = self.map.draw_trajectory(
                    input_function, constants.DRAW_MODE_ON_INITIAL
                )
                if collision_point is not None:
                    collision_point = helpers.transform_point_display2map_map2display(
                        collision_point, self.map_dimensions.height
                    )
                    raise types.CollisionError(collision_point, self.map.map_size[1])
                self.error_message_field.update_text(
                    self.error_message_field.blank_text
                )

                self.function_part_passed = True
                self.active_input_field = self.integral_input_field

        except ValueError as e:
            error_message = str(e)
            new_text = types.Text(
                error_message,
                self.error_message_field.text.text_font,
                self.error_message_field.text.text_color,
                self.error_message_field.text.text_alignment,
            )
            self.error_message_field.update_text(new_text)
            self.function_input_field.visible = False
            self.error_message_field.visible = True

        except types.CollisionError as e:
            error_message = str(e)
            collision_point = helpers.transform_point_display2map_map2display(
                e.collision_point, self.map_dimensions.height
            )
            self.draw_collision_circles([collision_point])

            # Check if the error message would fit in the error message field
            # with the current font.
            current_font = self.error_message_field.text.text_font
            if (
                helpers.get_text_dimensions(error_message, current_font).width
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
            self.function_input_field.visible = False
            self.error_message_field.visible = True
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
            current_text = self.active_input_field.text
            if current_text == self.active_input_field.placeholder_text:
                new_text = types.Text(
                    character,
                    self.active_input_field.input_text.text_font,
                    self.active_input_field.input_text.text_color,
                    self.active_input_field.input_text.text_alignment,
                )
                self.active_input_field.cursor_visible = True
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
            self.active_input_field.update_text(new_text)
            return types.EventHandlingResult(self.location, True)
        else:
            return types.EventHandlingResult(self.location, False)

    def handle_event_MOUSEBUTTONDOWN(self, event):
        point_to_store = pygame.mouse.get_pos()
        point_to_store_y = point_to_store[1]
        if point_to_store_y < self.points_field.pos_y - self.points_field.border_width:

            point_to_store = helpers.transform_point_display2map_map2display(
                point_to_store, self.map_dimensions.height
            )

            self.stored_points.append(point_to_store)
            stored_points_list_text_width = helpers.get_text_dimensions(
                str(self.stored_points), self.points_field.default_text_font
            ).width

            if (
                len(self.stored_points) > self.max_stored_points
                or stored_points_list_text_width > self.points_field.width
            ):
                self.stored_points = self.stored_points[1:]

            stored_points_list_text_width = helpers.get_text_dimensions(
                str(self.stored_points), self.points_field.default_text_font
            ).width
            if (
                len(self.stored_points) > self.max_stored_points
                or stored_points_list_text_width > self.points_field.width
            ):
                self.stored_points = self.stored_points[1:]
            transformed_stored_points = [
                helpers.transform_point_display2map_map2display(
                    stored_point, self.map_dimensions.height
                )
                for stored_point in self.stored_points
            ]

            self.draw_stored_circles(transformed_stored_points)

            new_text = types.Text(
                str(self.stored_points),
                self.points_field.input_text.text_font,
                self.points_field.input_text.text_color,
                self.points_field.input_text.text_alignment,
            )
            self.points_field.update_text(new_text)

            return types.EventHandlingResult(self.location, True)
        return types.EventHandlingResult(self.location, False)
