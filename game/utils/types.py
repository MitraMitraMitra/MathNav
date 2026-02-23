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
Dimensions = namedtuple("Dimensions", ["width", "height"])
FunctionType = namedtuple("FunctionType", ["function_type", "degree"])


class CollisionError(Exception):
    """Exception raised when the ship is on a collision trajectory."""

    def __init__(self, collision_point, map_height):
        self.collision_point = collision_point
        if collision_point[1] < -map_height / 2 or map_height / 2 < collision_point[1]:
            self.message = f"Input function would cause collision at ({collision_point[0]}, {collision_point[1]}) (outside the visible map)."
        else:
            self.message = f"Input function would cause collision at ({collision_point[0]}, {collision_point[1]})."
        super().__init__(self.message)


class InsufficientPointsStored(Exception):
    """Exception raised when the user tries to generate a function with too few stored points."""

    def __init__(self, number_of_stored_points, required_number_of_points):
        number_of_additional_points_required = (
            required_number_of_points - number_of_stored_points
        )
        self.message = (
            "Insufficient number of points. Please select {} more point{}.".format(
                str(number_of_additional_points_required),
                "s" * bool(number_of_additional_points_required - 1),
            )
        )
        super().__init__(self.message)
