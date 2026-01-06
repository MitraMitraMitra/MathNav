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
ImageDimensions = namedtuple("ImageDimensions", ["width", "height"])


class CollisionError(Exception):
    """Exception raised when the ship is on a collision trajectory."""

    def __init__(self, collision_point, map_height):
        self.collision_point = collision_point
        if collision_point[1] < 0 or map_height < collision_point[1]:
            self.message = f"Input function would cause collision at ({collision_point[0]}, {collision_point[1]}) (outside the visible map)."
        else:
            self.message = f"Input function would cause collision at ({collision_point[0]}, {collision_point[1]})."
        super().__init__(self.message)
