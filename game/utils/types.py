from collections import namedtuple

Text = namedtuple("Text", ["text", "text_font", "text_color", "text_alignment"])
HighlightBorder = namedtuple("HighlightBorder", ["width_prop", "color"])
Location = namedtuple("Location", ["type", "stage_number", "level"])
NavigationRule = namedtuple("NavigationRule", ["button", "new_location"])
