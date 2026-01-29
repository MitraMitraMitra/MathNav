import ctypes

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)  # per-monitor DPI aware
except Exception:
    try:
        ctypes.windll.user32.SetProcessDPIAware()  # fallback
    except Exception:
        pass

import pygame

pygame.init()

desktop_w, desktop_h = pygame.display.get_desktop_sizes()[0]
screen = pygame.display.set_mode((desktop_w, desktop_h), pygame.FULLSCREEN)
screen_width, screen_height = screen.get_width(), screen.get_height()

from pages import MenuPage, StagesPage
from pages import get_page_at_location
from utils import constants, fonts, helpers

screen_w, screen_h = screen.get_size()
fonts.init_fonts(screen_h)


class Game:
    def __init__(self, screen, initial_pages=[]):
        self.screen = screen
        self.pages = initial_pages
        self.location_and_pages = {}
        for page in initial_pages:
            self.location_and_pages[page.location] = page
        first_location = list(self.location_and_pages)[0]
        self.previous_location = None
        self.previous_page = None
        self.current_location = first_location
        self.frame_up_to_date = False

    def add_page(self, location):
        new_page = get_page_at_location(self.screen, location)
        self.location_and_pages[location] = new_page

    def create_new_frame(self):
        if self.current_location != self.previous_location:
            if self.current_location not in self.location_and_pages:
                self.add_page(self.current_location)
            else:
                page = self.location_and_pages[self.current_location]
                page.reload()

            page = self.location_and_pages[self.current_location]
            page.set_up()
            pygame.display.update()

            self.previous_location = self.current_location

        else:
            page = self.location_and_pages[self.current_location]
            hover_check_result = page.check_for_hover()

            events = pygame.event.get()
            event_handling_result = page.handle_events(events)

            if (
                hover_check_result.visual_state_changed
                or event_handling_result.visual_state_changed
            ):
                page.set_up()
            pygame.display.update()

            self.current_location = event_handling_result.new_location


location = constants.MENU_LOCATION

level_image = None

menu_background = helpers.get_image(constants.MENU_BACKGROUND_IMAGE)
menu_background = pygame.transform.smoothscale(
    menu_background, (screen_width, screen_height)
)
menu_background = helpers.surface_to_pil_image(menu_background)

menu_page = MenuPage(screen, menu_background)
stages_page = StagesPage(screen)

game = Game(screen, [menu_page, stages_page])

# Run until the user asks to quit
running = True
c = 1

while running:
    game.create_new_frame()
    if game.current_location == constants.QUIT_LOCATION:
        running = False

pygame.quit()
