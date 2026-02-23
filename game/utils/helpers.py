import math
import os
import pygame
import json
from PIL import Image
from utils import types


def distance(point_a, point_b):
    """Return the Euclidean distance between two points A and B."""
    return math.sqrt((point_a[0] - point_b[0]) ** 2 + (point_a[1] - point_b[1]) ** 2)


def get_image(image):
    image_path = os.path.abspath(
        os.path.join(
            os.getcwd(),
            "..",
            "MathNav",
            "assets",
            "images",
            image,
        )
    )

    return pygame.image.load(image_path).convert_alpha()


def get_game_data():
    game_data_path = os.path.abspath(
        os.path.join(
            os.getcwd(),
            "..",
            "MathNav",
            "data",
            "data.json",
        )
    )
    with open(game_data_path, "r") as file:
        game_data = json.load(file)

    return game_data


def get_text_center_coordinates(
    field_position, field_dimensions, text_dimensions, alignment
):
    return (
        int(field_position[0]) + int((field_dimensions[0] - text_dimensions[0]) / 2),
        int(field_position[1]) + int((field_dimensions[1] - text_dimensions[1]) / 2),
    )


def get_text_dimensions(text, font):
    rendered_text = font.render(text, True, "red")
    width, height = rendered_text.get_size()
    return types.Dimensions(width, height)


def surface_to_pil_image(surface):
    surface = surface.convert_alpha()
    data = pygame.image.tostring(surface, "RGBA")
    return Image.frombytes("RGBA", surface.get_size(), data)


def pil_image_to_surface(image):
    mode = image.mode
    size = image.size
    data = image.tobytes()

    return pygame.image.fromstring(data, size, mode)


def set_opacity(img, opacity):
    img = img.convert("RGBA")
    img.putalpha(opacity)
    return img


def transform_point_display2map_map2display(point, map_height):
    """Transform a point
    from display coordinate system to map coordinate system
    and viceversa.
    """

    x = point[0]
    y = int(-point[1] + map_height / 2)
    return (x, y)
