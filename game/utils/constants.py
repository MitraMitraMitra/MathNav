from . import types

# Locations
MENU_LOCATION = types.Location("MENU", None, None, None)
STAGES_LOCATION = types.Location("STAGES", None, None, None)
QUIT_LOCATION = types.Location("QUIT", None, None, None)
LOADING_LOCATION = types.Location("LOADING", None, None, None)

# Colors
WHITE_COLOR = (255, 255, 255)
BLACK_COLOR = (0, 0, 0)
GRAY_COLOR = (237, 237, 237)
BLUE_COLOR = (0, 0, 255)
PLACEHOLDER_BLUE_COLOR = (150, 150, 255)
RED_COLOR = (255, 0, 0)
GREEN_COLOR = (0, 255, 0)
LIGHT_GREEN_COLOR = (100, 255, 100)
VALID_FORMULA_CHARACTERS = "xsincoe*p0123456789+-.()^//"

# Button Highlight Types
BLUE_HIGHLIGHT = types.HighlightBorder(0.05, BLUE_COLOR)

# Image files
MENU_BACKGROUND_IMAGE = "main_menu_background.png"

# Text cursor period (in frames per blink)
TEXT_CURSOR_PERIOD = 4

# UI elements names.
TEXT_FIELD_LOADING_PAGE = "TEXT_FIELD_LOADING_PAGE"
INPUT_FIELD_STAGE_1 = "INPUT_FIELD_STAGE_1"
ERROR_MESSAGE_FIELD_STAGE_1 = "ERROR_MESSAGE_FIELD_STAGE_1"
GENERATED = "GENERATED"
BUTTON_PLAY = "PLAY_BUTTON"
BUTTON_QUIT = "QUIT_BUTTON"
BUTTON_GO_GAME_LEVEL = "GO_BUTTON"
