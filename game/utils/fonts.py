import pygame

pygame.init()
w, h = pygame.display.get_desktop_sizes()[0]
pygame.display.quit()

tiny_font = pygame.font.SysFont("Roboto", int(h / 60))
small_font = pygame.font.SysFont("Roboto", int(h / 40))
medium_font = pygame.font.SysFont("Roboto", int(h / 30))
stage_font = pygame.font.SysFont("Roboto", int(h / 21))
level_font = pygame.font.SysFont("Roboto", int(h / 21))
level_input_placeholder_font = pygame.font.SysFont("Roboto", int(h / 50), italic=True)
