import pygame
from utils import animations, constants, helpers, fonts, types, ui
import create_map
from evaluator import compile_safe_function
from PIL import ImageDraw
from ..level import Level
import random
import numpy as np
from functions import polynomial_coeff2text


class Stage1Level(Level):
    def __init__(self, screen, location):

        self.screen_width, self.screen_height = screen.get_width(), screen.get_height()
        aspect_ratio = self.screen_width / self.screen_height

        points_field_params = {
            "name": constants.POINTS_FIELD,
            "pos_x": 0.005 * 1 / aspect_ratio,
            "pos_y": 0.915,
            "width_prop": 0.95 - 2 * 0.005 * 1 / aspect_ratio,
            "height_prop": 0.025,
            "border_width_prop": 0.005,
            "border_color": constants.BLACK_COLOR,
            "border_radius_prop": 0.0,
            "color": constants.GRAY_COLOR,
            "text": types.Text("", fonts.small_font, "red", "CENTER"),
            "placeholder_text": types.Text(
                "click anywhere on the map to store points (you need [VALUE-NOT-SET])",
                fonts.level_input_placeholder_font,
                constants.POINTS_FIELD_PLACEHOLDER_BLUE_COLOR,
                "CENTER",
            ),
        }

        input_field_params = {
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
                "press ENTER to calculate function",
                fonts.level_input_placeholder_font,
                constants.FUNCTION_INPUT_FIELD_PLACEHOLDER_BLUE_COLOR,
                "CENTER",
            ),
        }

        error_message_field_params = {
            "name": constants.ERROR_MESSAGE_FIELD,
            "pos_x": 0.005 * 1 / aspect_ratio,
            "pos_y": 0.95,
            "width_prop": 1 - 0.005 * 1 / aspect_ratio,
            "height_prop": 0.045,
            "border_width_prop": 0.005,
            "border_color": constants.RED_COLOR,
            "border_radius_prop": 0.0,
            "color": constants.GRAY_COLOR,
            "text": types.Text("", fonts.small_font, "red", "CENTER"),
        }

        sublevel_indicator_field_params = {
            "name": constants.SUBLEVEL_INDICATOR_FIELD,
            "pos_x": 0.95,
            "pos_y": 0.915,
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

        self.points_field = ui.InputField(
            points_field_params["name"],
            screen,
            points_field_params["pos_x"],
            points_field_params["pos_y"],
            points_field_params["width_prop"],
            points_field_params["height_prop"],
            points_field_params["border_width_prop"],
            points_field_params["border_color"],
            points_field_params["border_radius_prop"],
            points_field_params["color"],
            points_field_params["text"],
            points_field_params["placeholder_text"],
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
            self.points_field,
            self.error_message_field,
            self.sublevel_indicator_field,
            self.function_input_field,
        ]

        super().__init__(
            screen,
            location,
            ui_elements,
        )

        self.points_field.update_placeholder(
            "click anywhere on the map to store points (you need "
            + str(self.function_type.degree + 1)
            + ")"
        )

    def level_passed(self, coefficients, f):
        # Inform the user his answer is correct.
        new_text = types.Text(
            "CORRECT",
            fonts.small_font,
            constants.CORRECT_GREEN_COLOR,
            "CENTER",
        )
        self.points_field.update_text(new_text)

        function_text = polynomial_coeff2text(coefficients)
        new_text = types.Text(
            function_text,
            fonts.small_font,
            constants.BLACK_COLOR,
            "CENTER",
        )
        self.function_input_field.update_text(new_text)

        self.set_up()
        pygame.display.update()

        # Create animation for flying spaceship.
        spaceship_animation = animations.FlyingSpaceship(
            self.background,
            constants.LIGHT_BLUE_COLOR,
            self.map.ship_radius,
            f,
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

    def handle_event_ENTER_KEY(self):
        try:
            if len(self.stored_points) < self.max_stored_points:
                raise types.InsufficientPointsStored(
                    len(self.stored_points), self.max_stored_points
                )

            x = [stored_point[0] for stored_point in self.stored_points]
            y = [stored_point[1] for stored_point in self.stored_points]
            deg = self.max_stored_points - 1
            coefficients = np.polyfit(x, y, deg)

            def f(x):
                power = deg
                total = 0
                for coefficient in coefficients:
                    total = total + coefficient * x**power
                    power -= 1
                return total

            # Remove circles of stored points.
            self.background = self.initial_level_background
            # Draw trajectory given by calculated function.
            self.background = self.map.draw_trajectory(
                f, constants.DRAW_MODE_ON_INITIAL
            )
            # Check for collisions.
            collision_point = self.map.check_for_collisions(f, self.map.ship_radius)
            if collision_point is not None:
                collision_point = helpers.transform_point_display2map_map2display(
                    collision_point, self.map_dimensions.height
                )

                raise types.CollisionError(collision_point, self.map_dimensions.height)
            self.error_message_field.update_text(self.error_message_field.blank_text)
            self.level_passed(coefficients, f)

        except types.InsufficientPointsStored as e:
            error_message = str(e)
            new_text = types.Text(
                error_message,
                self.error_message_field.text.text_font,
                self.error_message_field.text.text_color,
                self.error_message_field.text.text_alignment,
            )
            self.error_message_field.update_text(new_text)
            self.function_input_field.show_placeholder()
            self.function_input_field.visible = False
            self.error_message_field.visible = True

        except types.CollisionError as e:
            error_message = str(e)
            circle_radius = self.map.ship_radius
            collision_point = helpers.transform_point_display2map_map2display(
                e.collision_point, self.map_dimensions.height
            )
            self.background = self.map.draw_circles(
                [collision_point],
                circle_radius,
                constants.COLOR_COLLISION_CIRCLE,
                constants.DRAW_MODE_ON_CURRENT,
            )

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
            self.function_input_field.show_placeholder()
            self.function_input_field.visible = False
            self.error_message_field.visible = True

        return types.EventHandlingResult(self.location, True)

    def handle_event_MOUSEBUTTONDOWN(self, event):
        point_to_store = pygame.mouse.get_pos()
        point_to_store_y = point_to_store[1]
        if point_to_store_y < self.points_field.pos_y - self.points_field.border_width:
            circle_radius = self.map.ship_radius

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
            # Draw circles for stored points.
            self.background = self.map.draw_circles(
                transformed_stored_points,
                circle_radius,
                constants.POINT_SELECTION_CIRCLE_COLOR,
                constants.DRAW_MODE_ON_INITIAL,
            )

            new_text = types.Text(
                str(self.stored_points),
                self.points_field.input_text.text_font,
                self.points_field.input_text.text_color,
                self.points_field.input_text.text_alignment,
            )
            self.points_field.update_text(new_text)

            return types.EventHandlingResult(self.location, True)
        return types.EventHandlingResult(self.location, False)
