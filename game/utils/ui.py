import pygame
from collections import namedtuple

Text = namedtuple("Text", ["text", "text_font", "text_color"])


class UIelement:
    def __init__(
        self,
        screen,
        pos_x_prop,
        pos_y_prop,
        width_prop,
        height_prop,
        border_radius_prop,
        color,
        text=None,
    ):
        self.screen = screen
        screen_width, screen_height = screen.get_width(), screen.get_height()
        self.pos_x = pos_x_prop * screen_width
        self.pos_y = pos_y_prop * screen_height
        self.width = width_prop * screen_width
        self.height = height_prop * screen_height
        self.border_radius = int(self.width * border_radius_prop)
        self.color = color
        self.text = text.text
        self.text_font = text.text_font
        self.text_color = text.text_color

    def show(self):
        pygame.draw.rect(
            self.screen,
            self.color,
            (self.pos_x, self.pos_y, self.width, self.height),
            border_radius=self.border_radius,
        )

    def display_text(self):
        if self.text is not None:
            rendered_text = self.text_font.render(self.text, True, self.text_color)
            text_width, text_height = rendered_text.get_size()
            self.screen.blit(
                rendered_text,
                (
                    int(self.pos_x) + int((self.width - text_width) / 2),
                    int(self.pos_y) + int((self.height - text_height) / 2),
                ),
            )


class Button(UIelement):
    def __init__(
        self,
        screen,
        pos_x_prop,
        pos_y_prop,
        width_prop,
        height_prop,
        border_radius_prop,
        color,
        text=None,
        border_highlight_width_prop=None,
        border_highlight_color=None,
    ):
        super().__init__(
            screen,
            pos_x_prop,
            pos_y_prop,
            width_prop,
            height_prop,
            border_radius_prop,
            color,
            text,
        )

        self.border_highlight_width = int(self.width * border_highlight_width_prop)
        self.border_highlight_color = border_highlight_color

    def highlight(self):
        # self.show()
        if self.border_highlight_width is not None:
            # print(self.border_radius)
            # print(self.border_highlight_width)
            pygame.draw.rect(
                self.screen,
                self.border_highlight_color,
                (
                    self.pos_x - self.border_highlight_width,
                    self.pos_y - self.border_highlight_width,
                    self.width + 2 * self.border_highlight_width,
                    self.height + 2 * self.border_highlight_width,
                ),
                width=self.border_highlight_width,
                border_radius=self.border_radius + self.border_highlight_width,
            )

    def has_mouse_on_it(self, mouse_pos_x, mouse_pos_y):
        if mouse_pos_x >= self.pos_x and mouse_pos_x <= self.pos_x + self.width:
            if mouse_pos_y >= self.pos_y and mouse_pos_y <= self.pos_y + self.height:
                return True
        return False


class LevelThumbnail(Button):
    def ciao(self):
        pass


class Page:
    def __init__(self, screen, color, ui_elements, events_handler, background=None):
        self.screen = screen
        self.color = color
        self.ui_elements = ui_elements
        self.events_handler = events_handler
        self.background = background

    def set_up(self):
        # self.screen.fill(self.color)
        if self.background is not None:
            self.screen.blit(self.background, (0, 0))
        for ui_element in self.ui_elements:
            ui_element.show()
            ui_element.display_text()

    def check_for_hover(self):
        mouse = pygame.mouse.get_pos()
        mouse_pos_x, mouse_pos_y = mouse[0], mouse[1]
        for ui_element in self.ui_elements:
            if ui_element.has_mouse_on_it(mouse_pos_x, mouse_pos_y):
                ui_element.highlight()
                # Only one UI element can be hovered over at once,
                # so no need to check more after finding one.
                break

    def handle_events(self, events):
        return self.events_handler(events)
