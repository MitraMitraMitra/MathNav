import pygame
from utils import helpers


class Game:
    def __init__(self, screen):
        self.screen = screen
        self.pages = []
        # self.locations = [page.current_location for page in pages]
        self.location_and_pages = {}  # dict(zip(self.locations, self.pages))
        self.previous_location = None
        self.current_location = None

    def add_page(self, location):
        new_page = helpers.get_page_at_location(location)
        self.location_and_pages[location] = new_page
        return new_page

    def create_new_frame(self):
        if self.current_location != self.previous_location:
            if self.current_location not in self.location_and_pages:
                page = self.add_page(location)
            else:
                page = self.location_and_pages[self.current_location]

            page.update()

        page.set_up()
        page.check_for_hover()
        events = pygame.event.get()
        location = page.handle_events(events)
        pygame.display.update()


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
        # print(
        #    "FOR {}, THE COORDINATES ARE {}".format(
        #        self.text, (self.pos_x, self.pos_y, self.width, self.height)
        #    )
        # )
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
                    self.pos_x,
                    self.pos_y,
                    self.width,
                    self.height,
                ),
                width=self.border_highlight_width,
                border_radius=self.border_radius,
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
    def __init__(
        self,
        screen,
        color,
        location,
        ui_elements,
        navigation_rules,
        background=None,
        higher_level_location=None,
    ):
        self.screen = screen
        self.color = color
        self.location = location
        self.ui_elements = ui_elements
        self.navigation_rules = navigation_rules
        self.background = background
        self.higher_level_location = higher_level_location

    def update(self):
        pass

    def set_up(self):
        self.screen.fill(self.color)
        if self.background is not None:
            self.screen.blit(self.background, (0, 0))
        for ui_element in self.ui_elements:
            ui_element.show()
            ui_element.display_text()
            # print("done showing " + ui_element.text)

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
        for event in events:
            if event.type == pygame.MOUSEBUTTONUP:
                mouse = pygame.mouse.get_pos()
                mouse_pos_x, mouse_pos_y = mouse[0], mouse[1]
                for navigation_rule in self.navigation_rules:
                    if navigation_rule.ui_element.has_mouse_on_it(
                        mouse_pos_x, mouse_pos_y
                    ):
                        return navigation_rule.destination_page
                for ui_element in self.ui_elements:
                    if ui_element.has_mouse_on_it(mouse_pos_x, mouse_pos_y):
                        self.handle_event(event, ui_element)
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                if self.higher_level_location is not None:
                    return self.higher_level_location

            # self.handle_event(event)

        return self.location

    def handle_event(self, event, ui_element=None):
        pass
