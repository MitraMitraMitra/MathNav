from screeninfo import get_monitors
from PIL import Image, ImageDraw

# import latexify
import random
import math
import copy
import os
from pygame import *
import pygame
import sys
import stage_one
from pages import LevelsPage, MenuPage, StagesPage

from utils import helpers, types, constants, ui

from pages import get_page_at_location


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

            page_tick_result = page.tick()

            if (
                hover_check_result.visual_state_changed
                or event_handling_result.visual_state_changed
                or page_tick_result.visual_state_changed
            ):
                page.set_up()
            pygame.display.update()

            self.current_location = event_handling_result.new_location


# pygame.init()

# Set up the drawing window
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)


# map_size = (get_monitors()[0].width, int(0.95 * get_monitors()[0].height))

# background = pygame.image.load(background_image_path).convert_alpha()

screen_width, screen_height = screen.get_width(), screen.get_height()
# width, height = screen.get_width(), screen.get_height()

# Optional: Scale background to fit the screen
# background = pygame.transform.scale(background, (width, height))

# light shade of the button
# colorLight = (170, 170, 170)

# dark shade of the button
# colorDark = (100, 100, 100)
# colorDark = (237, 237, 237)

# light_blue = (0, 193, 188)
# dark_blue = (0, 0, 255)

# small_font = pygame.font.SysFont("Roboto", 30)
# level_thumbnail_font = pygame.font.SysFont("Roboto", 60)


# small_font = pygame.font.SysFont("Courier New", 30)
# small_font = pygame.font.Font("Data70.ttf", 45)

# setting text color
# text_color = (255, 255, 255)
# text_color = (0, 0, 0)


# background levels button
# backgroundLevelsButton = ui.UIelement(screen, 0.395, 0.415, 0.16, 0.12, 0.1)

# levels button
# levels_button = ui.Button(
#    screen, 0.4, 0.425, 0.15, 0.1, 0.1, "PLAY", small_font, text_color
# )

# background quit button
# backgroundQuitButton = ui.UIelement(screen, 0.395, 0.565, 0.16, 0.12, 0.1)

# quit button
# quitButton = ui.Button(
#    screen, 0.4, 0.575, 0.15, 0.1, 0.1, "QUIT", small_font, text_color
# )

# background level linear
# backgroundLevelLinear = ui.UIelement(screen, 0.04, 0.039, 0.32, 0.325, 0.1)

# level linear
# LevelLinear = ui.LevelThumbnail(
#    screen, 0.05, 0.05, 0.3, 0.3, 0.1, "LINEAR", level_thumbnail_font, dark_blue
# )

# background back button
# backgroundBackButton = ui.UIelement(screen, 0.395, 0.565, 0.16, 0.12, 0.1)

# back button
# backButton = ui.Button(
#    screen, 0.4, 0.575, 0.15, 0.1, 0.1, "BACK", small_font, text_color
# )

# LEVEL background back button
# LEVELbackgroundBackButton = ui.UIelement(screen, 0.395, 0.365, 0.16, 0.12, 0.1)

# LEVEL back button
# LEVELbackButton = ui.Button(
#    screen, 0.4, 0.375, 0.15, 0.1, 0.1, "BACK", small_font, text_color
# )

# menu button
# MenuButton = ui.Button(screen, 0, 0.95, 0.1, 0.95, 0.1, "MENU", small_font, text_color)

# location
# location = types.Location("MENU", None, None)
location = constants.MENU_LOCATION

level_image = None

# menu_page.set_up()
# pygame.display.update()

menu_background = helpers.get_image(constants.MENU_BACKGROUND_IMAGE)
menu_background = pygame.transform.smoothscale(
    menu_background, (screen_width, screen_height)
)

# menu_page = MenuPage(screen)
# stages_page = None
# levels_page = None


menu_page = MenuPage(screen, menu_background)
stages_page = StagesPage(screen)
# levels_page = None

game = Game(screen, [menu_page, stages_page])

# Run until the user asks to quit
running = True
c = 1

while running:
    game.create_new_frame()
    if game.current_location == constants.QUIT_LOCATION:
        running = False


'''
while running:  # and c < 2000:
    # c = c + 1
    if location.type == "MENU":
        menu_page.set_up()
        menu_page.check_for_hover()
        events = pygame.event.get()
        location = menu_page.handle_events(events)
        # print("location is " + location)
        pygame.display.update()

    elif location.type == "STAGES":
        # stages_page = create_stages_page(screen)
        if stages_page.has_been_set_up:
            stages_page = StagesPage(screen)
        stages_page.set_up()
        stages_page.check_for_hover()
        events = pygame.event.get()
        location = stages_page.handle_events(events)
        pygame.display.update()

    elif location.type == "LEVELS":
        if levels_page is None:
            levels_page = LevelsPage(screen, location)
        # levels_page = create_levels_page(screen, location)
        levels_page.set_up()
        levels_page.check_for_hover()
        events = pygame.event.get()
        location = levels_page.handle_events(events)
        pygame.display.update()
        """
        # Fill the background with white
        screen.fill((190, 130, 50))

        # backgroundBackButton.set_color(light_blue)
        # backButton.set_color(colorDark)
        backButton.display_text()

        # Draw a solid blue circle in the center
        # pygame.draw.circle(screen, (0, 0, 255), (250, 550), 75)

        backButton.set_color(colorDark)
        backButton.display_text()

        # backgroundLevelLinear.set_color((0, 0, 255))
        LevelLinear.set_color((255, 255, 255))

        # stores the (x,y) coordinates into
        # the variable as a tuple
        mouse = pygame.mouse.get_pos()

        if backButton.has_mouse_on_it(mouse[0], mouse[1]):
            backgroundBackButton.set_color(dark_blue)
            backButton.set_color(colorDark)
            backButton.display_text()

        if LevelLinear.has_mouse_on_it(mouse[0], mouse[1]):
            backgroundLevelLinear.set_color((0, 0, 255))
            LevelLinear.set_color((255, 255, 255))
            # backButton.set_color(colorDark)
            LevelLinear.display_text()

        # checking for events
        for event in pygame.event.get():
            # checking if the mouse button was released
            if event.type == pygame.MOUSEBUTTONUP:
                mouse = pygame.mouse.get_pos()

                if backButton.has_mouse_on_it(mouse[0], mouse[1]):
                    location = "LEVELS"

                if LevelLinear.has_mouse_on_it(mouse[0], mouse[1]):
                    location = "GAME"

        pygame.display.update()
        """
    elif location.type == "QUIT":
        running = False

    elif location == "GAME1":
        # Fill the background with white
        screen.fill((255, 255, 255))

        # image = Image.open('images/img1.png')
        image = pygame.image.load("images/img1.png")

        # image = image.resize((width, height))
        image = pygame.transform.scale(image, (width, int(0.95 * height)))
        screen.blit(image, (0, 0))

        # draw MENU button
        pygame.draw.rect(
            screen,
            colorDark,
            (
                int(MenuButton.pos_x),
                int(MenuButton.pos_y),
                int(MenuButton.width),
                int(MenuButton.height),
            ),
        )

        # writing the MENU text on the MENU button
        screen.blit(
            textMenu,
            (
                buttonMenuX + int(buttonMenuW / 2) - 28,
                buttonMenuY + int(buttonMenuH / 2) - 30,
            ),
        )
        # Did the user click the window close button?
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONUP:
                mouse = pygame.mouse.get_pos()
                if MenuButton.has_mouse_on_it(mouse[0], mouse[1]):
                    location = "MENU"

                    # pygame.draw.rect(screen, colorLight, (int(MenuButton.pos_x_prop * width), int(MenuButton.pos_y_prop * height), int(MenuButton.width_prop * width), int(MenuButton.height_prop * height)))
    elif location == "GAME":
        if level_image == None:
            number_of_triangles = 250
            ship_radius = 15
            min_width = 50
            max_width = 400
            colour = (160, 100, 20)
            seed = 130
            level_type = LevelLinear.text.lower()

            level_image = stage_one.set_up_level(
                ship_radius,
                number_of_triangles,
                map_size,
                level_type,
                min_width,
                max_width,
                colour,
                seed,
            )

            # Convert to string of raw bytes
            mode = level_image.mode
            size = level_image.size
            print("size is ", size)
            data = level_image.tobytes()

            # Make a pygame surface from it
            background = pygame.image.fromstring(data, size, mode)

            # Now you can blit it in pygame
            # screen = pygame.display.set_mode(map_size)
            screen.blit(background, (0, 0))

        LEVELbackButton.set_color(colorDark)
        LEVELbackButton.display_text()

        quitButton.set_color(colorDark)
        quitButton.display_text()

        # stores the (x,y) coordinates into
        # the variable as a tuple
        mouse = pygame.mouse.get_pos()

        if LEVELbackButton.has_mouse_on_it(mouse[0], mouse[1]):
            LEVELbackgroundBackButton.set_color(dark_blue)
            LEVELbackButton.set_color(colorDark)
            LEVELbackButton.display_text()

        if quitButton.has_mouse_on_it(mouse[0], mouse[1]):
            backgroundBackButton.set_color(dark_blue)
            quitButton.set_color(colorDark)
            quitButton.display_text()

        pygame.display.update()

        # checking for events
        for event in pygame.event.get():
            # checking if the mouse button was released
            if event.type == pygame.MOUSEBUTTONUP:
                mouse = pygame.mouse.get_pos()

                if LEVELbackButton.has_mouse_on_it(mouse[0], mouse[1]):
                    location = "MENU"

                if quitButton.has_mouse_on_it(mouse[0], mouse[1]):
                    running = False

            if event.type == pygame.QUIT:
                running = False

    # if event.type == pygame.QUIT:
    #    running = False

    #    pygame.display.update()
'''
pygame.quit()
