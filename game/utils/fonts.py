import pygame

tiny_font = None
small_font = None
medium_font = None
stage_font = None
level_font = None
level_input_placeholder_font = None


def init_fonts(screen_height):
    global tiny_font, small_font, medium_font, stage_font, level_font, level_input_placeholder_font

    # Only font module needed; assume pygame.init() already done in main.
    if not pygame.font.get_init():
        pygame.font.init()

    tiny_font = pygame.font.SysFont("Roboto", int(screen_height / 60))
    small_font = pygame.font.SysFont("Roboto", int(screen_height / 40))
    medium_font = pygame.font.SysFont("Roboto", int(screen_height / 25))
    stage_font = pygame.font.SysFont("Roboto", int(screen_height / 21))
    level_font = pygame.font.SysFont("Roboto", int(screen_height / 21))
    level_input_placeholder_font = pygame.font.SysFont(
        "Roboto", int(screen_height / 50), italic=True
    )
