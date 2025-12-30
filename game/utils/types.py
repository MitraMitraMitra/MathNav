from collections import namedtuple

Text = namedtuple("Text", ["text", "text_font", "text_color", "text_alignment"])
HighlightBorder = namedtuple("HighlightBorder", ["width_prop", "color"])
Location = namedtuple("Location", ["type", "stage_number", "level", "new_location"])
NavigationRule = namedtuple("NavigationRule", ["button", "new_location"])
OverlapCheck = namedtuple("OverlapCheck", ["value", "point"])
EventHandlingResult = namedtuple(
    "EventHandlingResult", ["new_location", "visual_state_changed"]
)
PageTickResult = namedtuple("PageTickResult", ["new_location", "visual_state_changed"])
BoundaryPoint = namedtuple("BoundaryPoint", ["coordinates", "location"])
