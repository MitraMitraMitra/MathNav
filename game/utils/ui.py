import pygame


class UIelement:
    def __init__(
        self,
        screen,
        pos_x_prop,
        pos_y_prop,
        width_prop,
        height_prop,
        border_radius_prop,
    ):
        self.screen = screen
        screen_width, screen_height = screen.get_width(), screen.get_height()
        self.pos_x = pos_x_prop * screen_width
        self.pos_y = pos_y_prop * screen_height
        self.width = width_prop * screen_width
        self.height = height_prop * screen_height
        self.border_radius_prop = border_radius_prop

    def set_color(self, color):
        pygame.draw.rect(
            self.screen,
            color,
            (self.pos_x, self.pos_y, self.width, self.height),
            border_radius=int(self.width * self.border_radius_prop),
        )

    def has_mouse_on_it(self, mouse_pos_x, mouse_pos_y):
        if mouse_pos_x >= self.pos_x and mouse_pos_x <= self.pos_x + self.width:
            if mouse_pos_y >= self.pos_y and mouse_pos_y <= self.pos_y + self.height:
                return True
        return False


class Button(UIelement):
    def __init__(
        self,
        screen,
        pos_x_prop,
        pos_y_prop,
        width_prop,
        height_prop,
        border_radius_prop,
        text,
        text_font,
        text_color,
    ):
        super().__init__(
            screen,
            pos_x_prop,
            pos_y_prop,
            width_prop,
            height_prop,
            border_radius_prop,
        )

        self.text = text
        self.text_font = text_font
        self.text_color = text_color

    def display_text(self):
        rendered_text = self.text_font.render(self.text, True, self.text_color)
        text_width, text_height = rendered_text.get_size()
        self.screen.blit(
            rendered_text,
            (
                int(self.pos_x) + int((self.width - text_width) / 2),
                int(self.pos_y) + int((self.height - text_height) / 2),
            ),
        )


def __init__(self, id, name, Add, Emails):
    super().__init__(id, name, Add)
    self.Emails = Emails


class LevelThumbnail(Button):
    def ciao(self):
        pass
