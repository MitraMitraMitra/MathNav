import math
import os
import pygame
import json


def distance(point_a, point_b):
    """Return the Euclidean distance between two points A and B."""
    return math.sqrt((point_a[0] - point_b[0]) ** 2 + (point_a[1] - point_b[1]) ** 2)


def get_background():
    background_image_path = os.path.abspath(
        os.path.join(
            os.getcwd(),
            "..",
            "MathNav",
            "assets",
            "images",
            "main_menu_background.png",
        )
    )

    return pygame.image.load(background_image_path).convert_alpha()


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
