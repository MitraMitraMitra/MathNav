from utils import constants
from .menu import MenuPage
from .stages import StagesPage
from .levels import LevelsPage
from .loading import LoadingPage
from .game_levels import get_level_page


def get_page_at_location(screen, location):
    if location == constants.MENU_LOCATION:
        return MenuPage(screen)
    if location.type == constants.STAGES_LOCATION:
        return StagesPage(screen)
    if location.type == "LEVELS":
        return LevelsPage(screen, location)
    if location.type == "GAME_LEVEL":
        LevelPage = get_level_page(location)
        return LevelPage(screen, location)
    if location.type == "LOADING":
        return LoadingPage(screen, location)
