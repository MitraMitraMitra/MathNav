from collections import namedtuple

Text = namedtuple("Text", ["text", "text_font", "text_color"])
Location = namedtuple("Location", ["type", "stage_number", "level"])
NavigationRule = namedtuple("NavigationRule", ["ui_element", "destination_page"])
