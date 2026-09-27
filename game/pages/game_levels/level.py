import pygame
from utils import constants, helpers, fonts, types, ui
import create_map
import random
import functions


class Level(ui.Page):
    def __init__(self, screen, location, ui_elements):

        self.screen_width, self.screen_height = screen.get_width(), screen.get_height()

        self.mouse_is_visible = True
        self.level_background_color = constants.WHITE_COLOR
        self.map_obstacles_color = constants.OBSTACLES_COLOR
        self.level_location = location
        game_data = helpers.get_game_data()
        self.number_of_sublevels = game_data["unlocked_stages"][
            self.level_location.stage_number - 1
        ]["number_of_sublevels"]
        self.current_sublevel = 1

        self.active_input_field = ui_elements[-1]

        navigation_rules = []

        self.higher_level_location = types.Location(
            "LEVELS", self.level_location.stage_number, None, None
        )

        self.map_dimensions = types.Dimensions(
            self.screen_width, int(0.91 * self.screen_height)
        )

        self.function_type = functions.get_function_type(location.level)
        if self.function_type.degree is not None:
            self.max_stored_points = self.function_type.degree + 1
        else:
            self.max_stored_points = 1
        self.stored_points = []

        self.map = self._create_map(
            self.map_dimensions.width, self.map_dimensions.height
        )
        self.initial_level_background = self.map.set_up_map()

        super().__init__(
            screen,
            self.mouse_is_visible,
            self.level_background_color,
            self.level_location,
            ui_elements,
            navigation_rules,
            self.initial_level_background,
            self.higher_level_location,
        )

    def update_placeholder(self):
        if self.function_type.function_type == "polynomial":
            self.points_field.update_placeholder(
                "click anywhere on the map to store points (you need "
                + str(self.max_stored_points)
                + ")"
            )
        else:
            self.points_field.update_placeholder(
                "click anywhere on the map to store points (max "
                + str(self.max_stored_points)
                + ")"
            )

    def reload(self):
        """Reload the page data."""
        # Create a new background when the level is revisited.
        self.initial_level_background = self.map.set_up_map()
        self.background = self.initial_level_background
        # Clear the points field.

        self.points_field.show_placeholder()
        self.stored_points = []
        # Clear all input fields.
        for input_field in self.input_fields:
            input_field.cursor_position_index = -1
            input_field.show_placeholder()
        # Clear the error message field.
        self.error_message_field.update_text(self.error_message_field.blank_text)
        # Reset the sublevel number.
        self.current_sublevel = 1
        self.sublevel_indicator_field.update_text(
            "{}/{}".format(self.current_sublevel, self.number_of_sublevels)
        )

    def _create_map(self, screen_width, screen_height):
        number_of_triangles = 250
        ship_radius = constants.SHIP_RADIUS
        collision_circle_radius = constants.COLLISION_CIRCLE_RADIUS
        stored_point_circle_radius = constants.STORED_POINT_CIRCLE_RADIUS
        min_width = 50
        max_width = 400
        color = self.map_obstacles_color
        trajectory_color = constants.LIGHT_BLUE_COLOR
        seed = 135
        function_type = self.function_type
        map_size = (screen_width, screen_height)
        map = create_map.Map(
            ship_radius,
            collision_circle_radius,
            stored_point_circle_radius,
            number_of_triangles,
            map_size,
            function_type,
            min_width,
            max_width,
            color,
            trajectory_color,
            seed,
        )
        return map

    def update(self):
        if self.current_sublevel < self.number_of_sublevels:
            self.current_sublevel += 1
            self.sublevel_indicator_field.update_text(
                "{}/{}".format(self.current_sublevel, self.number_of_sublevels)
            )
            self.function_type = functions.get_function_type(self.location.level)
            if self.function_type.degree is not None:
                self.max_stored_points = self.function_type.degree + 1
            else:
                self.max_stored_points = 5
            self.stored_points = []
            self.update_placeholder()
            self.points_field.show_placeholder()
            self.map = self._create_map(
                self.map_dimensions.width, self.map_dimensions.height
            )
            self.initial_level_background = self.map.set_up_map()
            self.background = self.initial_level_background
            return types.EventHandlingResult(self.location, True)

        else:
            return types.EventHandlingResult(self.higher_level_location, True)

    def handle_event_ENTER_KEY(self):
        return types.EventHandlingResult(self.location, False)

    def handle_event_BACKSPACE(self):
        return types.EventHandlingResult(self.location, False)

    def handle_event_LEFT_RIGHT(self, event):
        return types.EventHandlingResult(self.location, False)

    def handle_event_OTHER_KEYS(self, event):
        return types.EventHandlingResult(self.location, False)

    def handle_event_MOUSEBUTTONDOWN(self, event):
        return types.EventHandlingResult(self.location, False)

    def handle_event(self, event, ui_element=None):
        if event.type == pygame.KEYDOWN:
            if not self.function_input_field.visible:
                self.function_input_field.visible = True
                self.error_message_field.visible = False
                return types.EventHandlingResult(self.location, True)
            if self.active_input_field != None:
                # Check if RETURN key was pressed.
                if event.key == pygame.K_RETURN:
                    result = self.handle_event_ENTER_KEY()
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
        elif event.type == pygame.MOUSEBUTTONDOWN:
            result = self.handle_event_MOUSEBUTTONDOWN(event)
            self.function_input_field.visible = True
            self.error_message_field.visible = False
            return types.EventHandlingResult(self.location, True)
        else:
            return types.EventHandlingResult(self.location, False)

    def draw_collision_circles(self, collision_points):
        self.background = self.map.draw_circles(
            collision_points,
            self.map.collision_circle_radius,
            constants.COLOR_COLLISION_CIRCLE,
            constants.DRAW_MODE_ON_CURRENT,
        )

    def draw_stored_circles(self, stored_points):
        self.background = self.map.draw_circles(
            stored_points,
            self.map.stored_point_circle_radius,
            constants.POINT_SELECTION_CIRCLE_COLOR,
            constants.DRAW_MODE_ON_INITIAL,
        )
