import pygame
import time
from . import helpers, constants, types


class UIelement:
    def __init__(
        self,
        name,
        screen,
        pos_x_prop,
        pos_y_prop,
        width_prop,
        height_prop,
        border_width_prop,
        border_color,
        border_radius_prop,
        color,
        text=None,
    ):
        self.name = name
        self.screen = screen
        screen_width, screen_height = screen.get_width(), screen.get_height()
        self.pos_x = pos_x_prop * screen_width
        self.pos_y = pos_y_prop * screen_height
        self.field_coordinates = (self.pos_x, self.pos_y)
        self.width = width_prop * screen_width
        self.height = height_prop * screen_height
        self.field_dimensions = (self.width, self.height)
        self.border_width = int(screen_height * border_width_prop)
        self.border_color = border_color
        self.border_radius = int(screen_width * border_radius_prop)
        self.color = color
        self.text = text

        if text is not None:
            """
            self.text = text.text
            self.text_font = text.text_font
            self.text_color = text.text_color
            self.text_alignment = text.text_alignment
            """

            self.default_text_font = self.text.text_font

            self.rendered_text = self.text.text_font.render(
                self.text.text, True, self.text.text_color
            )
            self.blank_text = types.Text(
                "",
                self.text.text_font,
                self.text.text_color,
                self.text.text_alignment,
            )

        self.visible = True

    def show(self):
        pygame.draw.rect(
            self.screen,
            self.border_color,
            (
                self.pos_x - self.border_width,
                self.pos_y - self.border_width,
                self.width + 2 * self.border_width,
                self.height + 2 * self.border_width,
            ),
            width=self.border_width,
            border_radius=self.border_radius,
        )

        pygame.draw.rect(
            self.screen,
            self.color,
            (self.pos_x, self.pos_y, self.width, self.height),
            border_radius=self.border_radius,
        )

    def display_text(self):
        if self.text is not None:
            text_width, text_height = self.rendered_text.get_size()
            text_dimensions = (text_width, text_height)
            # indentation = int(text_width /
            text_center_coordinates = helpers.get_text_center_coordinates(
                self.field_coordinates,
                self.field_dimensions,
                text_dimensions,
                self.text.text_alignment,
            )
            self.screen.blit(
                self.rendered_text,
                text_center_coordinates,
            )

    def update_text(self, new_text):
        if isinstance(new_text, str):
            new_text = types.Text(
                new_text,
                self.text.text_font,
                self.text.text_color,
                self.text.text_alignment,
            )

        self.text = new_text
        self.rendered_text = new_text.text_font.render(
            self.text.text, True, self.text.text_color
        )

    def has_mouse_on_it(self, mouse_pos_x, mouse_pos_y):
        if mouse_pos_x >= self.pos_x and mouse_pos_x <= self.pos_x + self.width:
            if mouse_pos_y >= self.pos_y and mouse_pos_y <= self.pos_y + self.height:
                return True
        return False


class Button(UIelement):
    def __init__(
        self,
        name,
        screen,
        pos_x_prop,
        pos_y_prop,
        width_prop,
        height_prop,
        border_width_prop,
        border_color,
        border_radius_prop,
        color,
        text=None,
        highlight_border=None,
    ):
        super().__init__(
            name,
            screen,
            pos_x_prop,
            pos_y_prop,
            width_prop,
            height_prop,
            border_width_prop,
            border_color,
            border_radius_prop,
            color,
            text,
        )
        self.highlight_border = highlight_border

    def highlight(self):
        if self.highlight_border is not None:
            pygame.draw.rect(
                self.screen,
                self.highlight_border.color,
                (
                    self.pos_x,
                    self.pos_y,
                    self.width,
                    self.height,
                ),
                width=int(self.width * self.highlight_border.width_prop),
                border_radius=self.border_radius,
            )


class InputField(UIelement):
    def __init__(
        self,
        name,
        screen,
        pos_x_prop,
        pos_y_prop,
        width_prop,
        height_prop,
        border_width_prop,
        border_color,
        border_radius_prop,
        color,
        input_text,
        placeholder_text=None,
    ):
        super().__init__(
            name,
            screen,
            pos_x_prop,
            pos_y_prop,
            width_prop,
            height_prop,
            border_width_prop,
            border_color,
            border_radius_prop,
            color,
            input_text,
        )

        self.input_text = input_text
        self.cursor_dimensions = helpers.get_text_dimensions("x", input_text.text_font)
        self.cursor_visible = False
        self.cursor_position_index = -1
        self.placeholder_text = placeholder_text

        if placeholder_text is not None:
            self.rendered_placeholder_text = self.placeholder_text.text_font.render(
                self.placeholder_text.text, True, self.placeholder_text.text_color
            )

        self.showing_text_cursor = True

    def show_placeholder(self):
        self.update_text(self.placeholder_text)
        self.display_text()
        self.cursor_visible = False

    def show_cursor(self):
        text_width, text_height = self.rendered_text.get_size()
        text_dimensions = (text_width, text_height)
        text_center_coordinates = helpers.get_text_center_coordinates(
            self.field_coordinates,
            self.field_dimensions,
            text_dimensions,
            self.text.text_alignment,
        )

        if self.text.text != "":
            width_of_last_letter = helpers.get_text_dimensions(
                self.text.text[-1], self.text.text_font
            ).width
            text_width_up_to_cursor = helpers.get_text_dimensions(
                self.text.text[0 : self.cursor_position_index + 1], self.text.text_font
            ).width
        else:
            width_of_last_letter = 0
            text_width_up_to_cursor = 0
        cursor_position_x = int(text_center_coordinates[0] + text_width_up_to_cursor)
        cursor_position_y = text_center_coordinates[1]
        pygame.draw.rect(
            self.screen,
            self.input_text.text_color,
            (
                cursor_position_x,
                cursor_position_y,
                constants.CURSOR_WIDTH,
                self.cursor_dimensions.height,
            ),
        )

    def blink(self):
        pass


class LevelThumbnail(Button):
    def ciao(self):
        pass


class Page:
    def __init__(
        self,
        screen,
        mouse_is_visible,
        color,
        location,
        ui_elements,
        navigation_rules=[],
        background=None,
        higher_level_location=None,
    ):
        self.screen = screen
        self.mouse_is_visible = mouse_is_visible
        self.color = color
        self.location = location
        self.ui_elements = ui_elements
        self.buttons = [
            ui_element for ui_element in ui_elements if isinstance(ui_element, Button)
        ]
        self.input_fields = [
            ui_element
            for ui_element in ui_elements
            if isinstance(ui_element, InputField)
        ]
        if self.input_fields != []:
            self.active_input_field = self.input_fields[0]
            self.active_input_field.cursor_visible = False
        else:
            self.active_input_field = None
        self.navigation_rules = navigation_rules
        self.background = background
        self.higher_level_location = higher_level_location
        self.clock = 0
        self.last_update = time.time()
        self.highlighted_button = None
        self.animation_currently_running = None

    def tick(self):
        current_time = time.time()
        if current_time - self.last_update > constants.DEFAULT_PAGE_CLOCK_TICK:
            self.last_update = current_time
            return self.update()
        else:
            return types.PageTickResult(self.location, False)

    def update(self):
        return types.PageTickResult(self.location, False)

    def reload(self):
        pass

    def set_up(self):
        self.screen.fill(self.color)
        if self.background is not None:
            surface = helpers.pil_image_to_surface(self.background)
            self.screen.blit(surface, (0, 0))
        for ui_element in self.ui_elements:
            if ui_element.visible:
                ui_element.show()
                ui_element.display_text()
        for input_field in self.input_fields:
            if input_field.text.text == "":
                input_field.show_placeholder()
        if self.active_input_field != None and self.active_input_field.visible:
            if self.active_input_field.cursor_visible:
                self.active_input_field.show_cursor()

        pygame.mouse.set_visible(self.mouse_is_visible)

    def check_for_hover(self):
        mouse = pygame.mouse.get_pos()
        mouse_pos_x, mouse_pos_y = mouse[0], mouse[1]
        found_button_name = None
        for button in self.buttons:
            if button.has_mouse_on_it(mouse_pos_x, mouse_pos_y):
                button.highlight()
                found_button_name = button.name
                # Only one UI element can be hovered over at once,
                # so no need to check more after finding one.
                break
        if self.highlighted_button == found_button_name:
            return types.EventHandlingResult(self.location, False)
        else:
            self.highlighted_button = found_button_name
            return types.EventHandlingResult(self.location, True)

    def check_if_location_should_change(self):
        return self.location

    def handle_events(self, events):
        if self.animation_currently_running is not None:
            self.background = self.animation_currently_running.draw_next_frame()
            if self.animation_currently_running.finished_running:
                self.animation_currently_running = None
                return self.update()
            return types.EventHandlingResult(self.location, True)

        """
        new_location = self.check_if_location_should_change()
        if new_location != self.location:
            return types.EventHandlingResult(self.location, True)
        """

        for event in events:
            if event.type == pygame.MOUSEBUTTONUP:
                mouse = pygame.mouse.get_pos()
                mouse_pos_x, mouse_pos_y = mouse[0], mouse[1]
                for navigation_rule in self.navigation_rules:
                    if navigation_rule.button.has_mouse_on_it(mouse_pos_x, mouse_pos_y):
                        return types.EventHandlingResult(
                            navigation_rule.new_location, True
                        )

                for button in self.buttons:
                    if button.has_mouse_on_it(mouse_pos_x, mouse_pos_y):
                        return self.handle_event(event, button)

            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                if self.higher_level_location is not None:
                    return types.EventHandlingResult(self.higher_level_location, True)

            else:
                result = self.handle_event(event)
                if result != None:
                    return result
        return types.EventHandlingResult(self.location, False)

    def handle_event(self, event, button=None):
        pass
