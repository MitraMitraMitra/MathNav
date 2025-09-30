from . import types

# Locations
MENU_LOCATION = types.Location("MENU", None, None)
STAGES_LOCATION = types.Location("STAGES", None, None)
QUIT_LOCATION = types.Location("QUIT", None, None)

# Colors
WHITE_COLOR = (255, 255, 255)
GRAY_COLOR = (237, 237, 237)
DARKBLUE_COLOR = (0, 0, 255)
RED_COLOR = (255, 0, 0)
GREEN_COLOR = (0, 255, 0)
LIGHT_GREEN_COLOR = (100, 255, 100)
VALID_FORMULA_CHARACTERS = "xsincoe*p0123456789+-.()^//"

# Button Highlight Types
BLUE_HIGHLIGHT = types.HighlightBorder(0.05, DARKBLUE_COLOR)

# Image files
MENU_BACKGROUND_IMAGE = "main_menu_background.png"
