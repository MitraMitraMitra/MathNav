from utils import constants
from menu import MenuPage
from menu import StagesPage
from menu import MenuPage
from game_levels import get_level_page


def get_page_at_location(screen, location):
    if location == constants.MENU_LOCATION:
        return MenuPage(screen)
    if location.type == constants.STAGES_LOCATION:
        return StagesPage(screen)
    if location.type == "LEVELS":
        return StagesPage(screen)
    if location.type == "GAME_LEVEL":
        return get_level_page(location)
