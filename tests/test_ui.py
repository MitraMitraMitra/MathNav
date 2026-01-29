import unittest
from unittest.mock import patch, call
import game.utils.ui as ui
from game.utils import fonts, types
import pygame

# Prepare UIelement object.
desktop_w, desktop_h = pygame.display.get_desktop_sizes()[0]
test_parameters = {
    "name": "test ui element",
    "screen": pygame.display.set_mode((desktop_w, desktop_h), pygame.FULLSCREEN),
    "pos_x_prop": 0.4,
    "pos_y_prop": 0.5,
    "width_prop": 0.2,
    "height_prop": 0.3,
    "border_width_prop": 0.001,
    "border_color": "red",
    "border_radius_prop": 0,
    "color": "blue",
    "text": types.Text("TEST", fonts.small_font, "black", "CENTER"),
}

test_ui = ui.UIelement(
    test_parameters["name"],
    test_parameters["screen"],
    test_parameters["pos_x_prop"],
    test_parameters["pos_y_prop"],
    test_parameters["width_prop"],
    test_parameters["height_prop"],
    test_parameters["border_width_prop"],
    test_parameters["border_color"],
    test_parameters["border_radius_prop"],
    test_parameters["color"],
    test_parameters["text"],
)


# Test cases for the UIelement class
class TestUIelement(unittest.TestCase):
    def test_show(self):
        with patch("pygame.draw.rect") as mock_rect:
            test_ui.show()

        upper_left_width_height_rect_1 = (
            test_ui.pos_x - test_ui.border_width,
            test_ui.pos_y - test_ui.border_width,
            test_ui.width + 2 * test_ui.border_width,
            test_ui.height + 2 * test_ui.border_width,
        )

        upper_left_width_height_rect_2 = (
            test_ui.pos_x,
            test_ui.pos_y,
            test_ui.width,
            test_ui.height,
        )

        # Test that there were exactly two pygame.draw.rect calls.
        assert len(mock_rect.call_args_list) == 2

        # First pygame.draw.rect call
        assert mock_rect.call_args_list[0] == call(
            test_ui.screen,
            test_ui.border_color,
            upper_left_width_height_rect_1,
            width=test_ui.border_width,
            border_radius=test_ui.border_radius,
        )

        # Second pygame.draw.rect call
        assert mock_rect.call_args_list[1] == call(
            test_ui.screen,
            test_ui.color,
            upper_left_width_height_rect_2,
            border_radius=test_ui.border_radius,
        )


if __name__ == "__main__":
    unittest.main()
