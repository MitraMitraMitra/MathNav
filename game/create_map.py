from PIL import Image, ImageDraw
import random
import math
import os

print(os.getcwd())
from utils import helpers
import os


class Triangle:
    def __init__(self, map_size, width, left_corner, height, orientation, colour):
        self.map_size = map_size
        self.half_width = int(width / 2)
        self.left_corner = left_corner
        self.height = height
        if orientation == "down":
            self.slope = height / self.half_width
        else:
            self.slope = -height / self.half_width
            self.height = -height
        self.orientation = orientation
        self.colour = colour

    def _get_points_on_left_side(self):
        # Return the points on the left side of the triangle.
        points_on_left_side = []
        for x in range(0, self.half_width):
            y = int(x * self.slope)
            x = int(x + self.left_corner[0])
            points_on_left_side.append((x, y))

        # Make Y component of points positive.
        if self.orientation == "up":
            # Exclude the first point because that one is right on the bottom border of the screen,
            # and we cannot draw there.
            points_on_left_side = [
                (point[0], point[1] + self.map_size[1])
                for point in points_on_left_side
                if point[1] + self.map_size[1] < self.map_size[1]
            ]
        return points_on_left_side

    def _get_points_on_right_side(self):
        """Return the points on the right side of the triangle."""
        points_on_right_side = []
        for x in range(0, self.half_width):
            y = int(self.height - x * self.slope)
            x = int(x + self.left_corner[0] + self.half_width)
            points_on_right_side.append((x, y))

        # Make Y component of points positive.
        if self.orientation == "up":
            # Exclude the first point because that one is right on the bottom border of the screen,
            # and we cannot draw there.
            points_on_right_side = [
                (point[0], point[1] + self.map_size[1])
                for point in points_on_right_side
                if point[1] + self.map_size[1] < self.map_size[1]
            ]
        return points_on_right_side

    def check_overlap_with_trajectory(self, f, ship_radius):
        """Check if the given trajectory of a ship of a given radius
        (i.e. graph of function with a given margin)
        overlaps with the triangle.
        """

        points_on_left_and_right_sides = (
            self._get_points_on_left_side() + self._get_points_on_right_side()
        )
        # Filter out points that are outside the map.
        points_on_left_and_right_sides = [
            point
            for point in points_on_left_and_right_sides
            if (0 < point[0] and point[0] < self.map_size[0])
        ]
        for point in points_on_left_and_right_sides:
            start_x = point[0] - ship_radius
            end_x = point[0] + ship_radius
            if start_x < 0:
                start_x = 0
            if end_x + ship_radius > self.map_size[0]:
                end_x = self.map_size[0]
            for x in range(start_x, end_x + 1):
                y = int(self.map_size[1] / 2 - f(x))
                if helpers.distance(point, (x, y)) <= ship_radius:
                    return True
        return False


def draw_triangle(draw_context, triangle, colour):
    """Draw a triangle on the draw context with the given parameters."""
    left_corner = triangle.left_corner
    draw_context.polygon(
        [
            (left_corner[0], left_corner[1]),
            (left_corner[0] + 2 * triangle.half_width, left_corner[1]),
            (left_corner[0] + triangle.half_width, left_corner[1] + triangle.height),
        ],
        fill=colour,
    )


def generate_triangles(
    map_size, f, min_width, max_width, ship_radius, number_of_triangles, colour, seed
):
    rdgr = random.Random(seed)
    triangles = []
    while len(triangles) < number_of_triangles:
        width = rdgr.randint(min_width, max_width)
        orientation = rdgr.choice(["down", "up"])
        if orientation == "down":
            generated_valid_triangle = False
            while not generated_valid_triangle:
                left_corner = (rdgr.randint(-200, map_size[0]), 0)

                # It would be more likely to find a valid triangle
                # if this line would be
                # maximum_height = int(map_size[1] / 2 - f(left_corner[0] - ship_radius))
                # but in this way, the distribution of generated triangles is skewed
                # in a way that makes it more likely that the triangle tip will be
                # close to the trajectory.
                maximum_height = int(map_size[1] / 2 - f(left_corner[0]))
                if maximum_height > 0.01 * map_size[1]:
                    height = rdgr.randint(0, maximum_height)
                    triangle = Triangle(
                        map_size, width, left_corner, height, orientation, colour
                    )
                    if not triangle.check_overlap_with_trajectory(f, ship_radius):
                        generated_valid_triangle = True

        if orientation == "up":
            generated_valid_triangle = False
            while not generated_valid_triangle:
                left_corner = (random.randint(-200, map_size[0]), map_size[1])

                # It would be more likely to find a valid triangle
                # if this line would be
                # maximum_height = int(map_size[1] / 2 + f(left_corner[0]) - ship_radius)
                # but in this way, the distribution of generated triangles is skewed
                # in a way that makes it more likely that the triangle tip will be
                # close to the trajectory.
                maximum_height = int(map_size[1] / 2 + f(left_corner[0]))
                if maximum_height > 0.01 * map_size[1]:
                    height = random.randint(0, maximum_height)
                    triangle = Triangle(
                        map_size, width, left_corner, height, orientation, colour
                    )
                    if not triangle.check_overlap_with_trajectory(f, ship_radius):
                        generated_valid_triangle = True
        triangles.append(triangle)
    return triangles


"""
ship_radius = 30
number_of_triangles = 550
map_size = (get_monitors()[0].width, get_monitors()[0].height)
img = Image.new("RGB", (map_size[0], map_size[1]), "white")
print(map_size[0], map_size[1])
pixels = img.load()
d = ImageDraw.Draw(img)

ship_radius = 15
min_width = 50
max_width = 400
colour = (160, 100, 20)
seed = 100

triangles = generate_triangles(
    map_size, f, min_width, max_width, ship_radius, number_of_triangles, colour, seed
)
print("CREATED " + str(len(triangles)) + " TRIANGLES")

for triangle in triangles:
    draw_triangle(d, triangle)

for x in range(0, map_size[0]):
    y = int(map_size[1] / 2 - f(x))
    if 0 < y and y < map_size[1]:
        pixels[x, int(map_size[1] / 2 - f(x))] = (0, 0, 0)

img.show()
"""
