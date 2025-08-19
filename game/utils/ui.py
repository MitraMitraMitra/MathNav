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
    def set_text(self, text, font, color):
        text = font.render(text, True, color)
        text_width, text_height = text.get_size()
        self.screen.blit(
            text,
            (
                int(self.pos_x) + int((self.width - text_width) / 2),
                int(self.pos_y) + int((self.height - text_height) / 2),
            ),
        )


class LevelThumbnail(UIelement):
    def ciao(self):
        pass
