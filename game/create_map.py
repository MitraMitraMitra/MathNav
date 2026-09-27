from PIL import Image, ImageDraw
import random
import math
import os
from utils import constants, helpers, types
from functions import get_function_for_level
from screeninfo import get_monitors
import pygame
import copy


class Map:
    def __init__(
        self,
        ship_radius,
        collision_circle_radius,
        stored_point_circle_radius,
        number_of_triangles,
        map_size,
        function_type,
        min_width,
        max_width,
        color,
        trajectory_color,
        seed=100,
    ):

        self.number_of_triangles = number_of_triangles
        self.ship_radius = ship_radius
        self.collision_circle_radius = collision_circle_radius
        self.stored_point_circle_radius = stored_point_circle_radius
        self.function_type = function_type
        self.min_width = min_width
        self.max_width = max_width
        self.boundary_points = []
        self.map_size = map_size
        self.color = color
        self.trajectory_color = trajectory_color
        self.seed = seed
        self.f = None

    def generate_triangles(self):
        rdgr = random.Random(self.seed)
        triangles = []
        while len(triangles) < self.number_of_triangles:
            width = rdgr.randint(self.min_width, self.max_width)
            orientation = rdgr.choice(["down", "up"])
            if orientation == "down":
                generated_valid_triangle = False
                while not generated_valid_triangle:
                    left_corner = (rdgr.randint(-200, self.map_size[0]), 0)

                    # It would be more likely to find a valid triangle
                    # if this line would be
                    # maximum_height = int(self.map_size[1] / 2 - f(left_corner[0] - ship_radius))
                    # but in this way, the distribution of generated triangles is skewed
                    # in a way that makes it more likely that the triangle tip will be
                    # close to the trajectory.
                    # maximum_height = int(self.map_size[1] / 2 - self.f(left_corner[0]))
                    maximum_height = int(
                        self.map_size[1] / 2 - self.f(left_corner[0] - self.ship_radius)
                    )
                    if maximum_height > 0.01 * self.map_size[1]:
                        height = rdgr.randint(0, maximum_height)
                        triangle = Triangle(
                            self.map_size,
                            width,
                            left_corner,
                            height,
                            orientation,
                            self.color,
                        )
                        function_overlaps_with_traj = (
                            triangle.check_overlap_with_trajectory_using_slope(
                                self.f, self.ship_radius
                            )
                        )
                        if not function_overlaps_with_traj:
                            generated_valid_triangle = True

            if orientation == "up":
                generated_valid_triangle = False
                while not generated_valid_triangle:
                    left_corner = (
                        rdgr.randint(-200, self.map_size[0]),
                        self.map_size[1],
                    )

                    # It would be more likely to find a valid triangle
                    # if this line would be
                    # maximum_height = int(self.map_size[1] / 2 + f(left_corner[0]) - self.ship_radius)
                    # but in this way, the distribution of generated triangles is skewed
                    # in a way that makes it more likely that the triangle tip will be
                    # close to the trajectory.
                    maximum_height = int(
                        self.map_size[1] / 2 + self.f(left_corner[0] - self.ship_radius)
                    )
                    # maximum_height = int(self.map_size[1] / 2 + self.f(left_corner[0]))
                    if maximum_height > 0.01 * self.map_size[1]:
                        height = rdgr.randint(0, maximum_height)
                        triangle = Triangle(
                            self.map_size,
                            width,
                            left_corner,
                            height,
                            orientation,
                            self.color,
                        )
                        function_overlaps_with_traj = (
                            triangle.check_overlap_with_trajectory_using_slope(
                                self.f, self.ship_radius
                            )
                        )
                        if not function_overlaps_with_traj:
                            generated_valid_triangle = True

            triangles.append(triangle)
        return triangles

    def get_boundary_points(self, triangles):
        lower_bound_points_unfiltered = []
        upper_bound_points_unfiltered = []
        for triangle in triangles:
            if triangle.orientation == "up":
                lower_bound_points_unfiltered = (
                    lower_bound_points_unfiltered + triangle.edge_points
                )
            else:
                upper_bound_points_unfiltered = (
                    upper_bound_points_unfiltered + triangle.edge_points
                )

        lower_bound_points_unfiltered = sorted(
            lower_bound_points_unfiltered, key=lambda point: point[0]
        )
        upper_bound_points_unfiltered = sorted(
            upper_bound_points_unfiltered, key=lambda point: point[0]
        )

        lower_bound_points_filtered = []
        upper_bound_points_filtered = []
        index = 0
        # Lower bounds.
        while index < len(lower_bound_points_unfiltered):
            current_x_value = lower_bound_points_unfiltered[index][0]
            x_value = current_x_value
            y_values = []
            while (
                index < len(lower_bound_points_unfiltered)
                and x_value == current_x_value
            ):
                y_values.append(lower_bound_points_unfiltered[index][1])
                x_value = lower_bound_points_unfiltered[index][0]
                index = index + 1
            mini_y = min(y_values)
            if 0 < mini_y < self.map_size[1]:
                lower_bound_points_filtered.append(
                    types.BoundaryPoint((current_x_value, mini_y), "lower")
                )

        index = 0
        # Upper bounds.
        while index < len(upper_bound_points_unfiltered):
            current_x_value = upper_bound_points_unfiltered[index][0]
            x_value = current_x_value
            y_values = []
            while (
                index < len(upper_bound_points_unfiltered)
                and x_value == current_x_value
            ):
                y_values.append(upper_bound_points_unfiltered[index][1])
                x_value = upper_bound_points_unfiltered[index][0]
                index = index + 1
            maxi_y = max(y_values)
            if 0 < maxi_y < self.map_size[1]:
                upper_bound_points_filtered.append(
                    types.BoundaryPoint((current_x_value, maxi_y), "upper")
                )

        return lower_bound_points_filtered, upper_bound_points_filtered

    def check_for_collisions(self, f, ship_radius):
        for boundary_point in self.boundary_points:
            trajectory_point = (
                boundary_point.coordinates[0],
                int(self.map_size[1] / 2 - f(boundary_point.coordinates[0])),
            )

            # Check if the trajectory point is inside a triangle.
            traj_point_inside_lower_triangle = (
                boundary_point.location == "lower"
                and trajectory_point[1] > boundary_point.coordinates[1]
            )

            traj_point_inside_upper_triangle = (
                boundary_point.location == "upper"
                and trajectory_point[1] < boundary_point.coordinates[1]
            )

            if traj_point_inside_lower_triangle or traj_point_inside_upper_triangle:
                return trajectory_point

            # Check if the trajectory point is too close to a boundary point.
            if (
                helpers.distance(trajectory_point, boundary_point.coordinates)
                <= ship_radius
            ):
                return trajectory_point

        return None

    def draw_circles(self, points, circle_radius, color, draw_mode):
        """Draw circles over a map image.

        Arguments:
        points -- a list of coordinate tuples
        circle_radius -- the radius of the circles
        color -- the color of the circles
        draw_mode -- whether they should be drawn over the initial or the current map image
        """

        if draw_mode == constants.DRAW_MODE_ON_INITIAL:
            img = copy.deepcopy(self.initial_image)
        if draw_mode == constants.DRAW_MODE_ON_CURRENT:
            img = self.current_image

        d = ImageDraw.Draw(img)

        for point in points:
            if circle_radius < 1:
                raise ValueError(
                    "YOU'RE TRYING TO DRAW A CRICLE OF NEGATIVE RADIUS (SEE CODE BELOW)!"
                )
            smaller_circle_radius = circle_radius - 1
            shape_of_smaller_circle = [
                (point[0] - smaller_circle_radius, point[1] - smaller_circle_radius),
                (point[0] + smaller_circle_radius, point[1] + smaller_circle_radius),
            ]
            d.arc(shape_of_smaller_circle, start=0, end=360, fill=color)

            shape_of_actual_circle = [
                (point[0] - circle_radius, point[1] - circle_radius),
                (point[0] + circle_radius, point[1] + circle_radius),
            ]
            d.arc(shape_of_actual_circle, start=0, end=360, fill=color)

        self.current_image = copy.deepcopy(img)

        return img

    def set_up_map(self, function_type=None):

        if function_type:
            self.function_type = function_type

        self.f = get_function_for_level(self.function_type, self.map_size)

        img = Image.new(
            "RGBA", (self.map_size[0], self.map_size[1]), constants.WHITE_COLOR
        )
        pixels = img.load()
        # d = ImageDraw.Draw(img)
        self.initial_image = img

        triangles = self.generate_triangles()

        self.initial_image = self.draw_triangles(
            triangles, constants.DRAW_MODE_ON_INITIAL
        )

        # create_map.draw_triangles(d, triangle, color)

        self.initial_image = self.draw_trajectory(
            self.f, constants.DRAW_MODE_ON_INITIAL
        )

        # for x in range(0, self.map_size[0]):
        #    y = int(self.map_size[1] / 2 - self.f(x))
        #    if 0 < y and y < self.map_size[1]:
        #        pixels[x, int(self.map_size[1] / 2 - self.f(x))] = (0, 0, 0)

        lower_bound_points_filtered, upper_bound_points_filtered = (
            self.get_boundary_points(triangles)
        )
        self.boundary_points = lower_bound_points_filtered + upper_bound_points_filtered
        for boundary_point in self.boundary_points:
            x = boundary_point.coordinates[0]
            y = boundary_point.coordinates[1]
            if 0 < x and x < self.map_size[0] and 0 < y and y < self.map_size[1]:
                try:
                    pixels[x, int(y - self.map_size[1])] = (255, 0, 0)
                except:
                    pass

        self.current_image = copy.deepcopy(self.initial_image)
        # mode = self.current_image.mode
        # size = self.current_image.size
        # data = self.current_image.tobytes()

        # Make a pygame surface from it
        # img = pygame.image.fromstring(data, size, mode)

        return self.initial_image

    def draw_trajectory(self, f, draw_mode):
        if draw_mode == constants.DRAW_MODE_ON_INITIAL:
            img = copy.deepcopy(self.initial_image)
        if draw_mode == constants.DRAW_MODE_ON_CURRENT:
            img = self.current_image
        pixels = img.load()
        for x_coordinate in range(0, self.map_size[0]):
            y_coordinate = int(self.map_size[1] / 2 - f(x_coordinate))
            if 0 < y_coordinate and y_coordinate < self.map_size[1]:
                pixels[x_coordinate, y_coordinate] = self.trajectory_color
        self.current_image = copy.deepcopy(img)

        # mode = img.mode
        # size = img.size
        # data = img.tobytes()

        # Make a pygame surface from it
        # img = pygame.image.fromstring(data, size, mode)

        return img

    def draw_triangles(self, triangles, draw_mode):
        """Draw a triangle on the draw context with the given parameters."""
        if draw_mode == constants.DRAW_MODE_ON_INITIAL:
            img = copy.deepcopy(self.initial_image)
        if draw_mode == constants.DRAW_MODE_ON_CURRENT:
            img = self.current_image

        draw_context = ImageDraw.Draw(img)

        for triangle in triangles:
            left_corner = triangle.left_corner
            draw_context.polygon(
                [
                    (left_corner[0], left_corner[1]),
                    (left_corner[0] + 2 * triangle.half_width, left_corner[1]),
                    (
                        left_corner[0] + triangle.half_width,
                        left_corner[1] + triangle.height,
                    ),
                ],
                fill=triangle.color,
            )

        self.current_image = copy.deepcopy(img)

        return img


class Triangle:
    def __init__(self, map_size, width, left_corner, height, orientation, color):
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
        self.color = color
        self.edge_points = []

    def _get_points_on_left_edge(self):
        # Return the points on the left edge of the triangle.
        points_on_left_edge = []
        for x in range(0, self.half_width):
            y = int(x * self.slope)
            x = int(x + self.left_corner[0])
            points_on_left_edge.append((x, y))

        # Make Y component of points positive.
        if self.orientation == "up":
            # Exclude the first point because that one is right on the bottom border of the screen,
            # and we cannot draw there.
            points_on_left_edge = [
                (point[0], point[1] + self.map_size[1])
                for point in points_on_left_edge
                if point[1] + self.map_size[1] < self.map_size[1]
            ]
        return points_on_left_edge

    def _get_points_on_right_edge(self):
        """Return the points on the right edge of the triangle."""
        points_on_right_edge = []
        for x in range(0, self.half_width):
            y = int(self.height - x * self.slope)
            x = int(x + self.left_corner[0] + self.half_width)
            points_on_right_edge.append((x, y))

        # Make Y component of points positive.
        if self.orientation == "up":
            # Exclude the first point because that one is right on the bottom border of the screen,
            # and we cannot draw there.
            points_on_right_edge = [
                (point[0], point[1] + self.map_size[1])
                for point in points_on_right_edge
                if point[1] + self.map_size[1] < self.map_size[1]
            ]
        return points_on_right_edge

    def check_overlap_with_trajectory_using_slope(self, f, ship_radius):
        """Check if the given trajectory of a ship of a given radius
        (i.e. graph of function with a given margin)
        overlaps with the triangle.
        """

        points_on_left_and_right_edges = (
            self._get_points_on_left_edge() + self._get_points_on_right_edge()
        )
        # Filter out points that are outedge the map.
        points_on_left_and_right_edges = [
            point
            for point in points_on_left_and_right_edges
            if (0 < point[0] and point[0] < self.map_size[0])
        ]
        for point in points_on_left_and_right_edges:
            start_of_function_check_subdomain = point[0] - ship_radius
            end_of_function_check_subdomain = point[0] + ship_radius
            if start_of_function_check_subdomain < 0:
                start_of_function_check_subdomain = 0
            if end_of_function_check_subdomain + ship_radius > self.map_size[0]:
                end_of_function_check_subdomain = self.map_size[0]
            for x in range(
                start_of_function_check_subdomain, end_of_function_check_subdomain + 1
            ):
                y = int(self.map_size[1] / 2 - f(x))
                if helpers.distance(point, (x, y)) <= ship_radius:
                    return True

        self.edge_points = points_on_left_and_right_edges
        return False

    def check_overlap_with_trajectory_using_points(self, f, ship_radius):
        for edge_point in self.edge_points:
            function_point = (
                edge_point[0],
                int(self.map_size[1] / 2 - f(edge_point[0])),
            )
            if self.orientation == "up" and function_point[1] > edge_point[1]:
                return types.OverlapCheck(True, edge_point[0])
            if self.orientation == "down" and function_point[1] < edge_point[1]:
                return types.OverlapCheck(True, edge_point[0])
            if helpers.distance(edge_point, function_point) <= ship_radius:
                return types.OverlapCheck(True, edge_point[0])

    # def set_edge_points(self, points):
    #    self.edge_points = points


"""
number_of_triangles = 250
ship_radius = 15
min_width = 50
max_width = 400
color = (160, 100, 20)
seed = 135
level_type = "linear"
pygame.init()
w, h = pygame.display.get_desktop_sizes()[0]  # primary display
pygame.display.quit()
map_size = (w, h)

img = set_up_level(
    ship_radius,
    number_of_triangles,
    map_size,
    level_type,
    min_width,
    max_width,
    color,
    seed,
)
img.show()
"""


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
color = (160, 100, 20)
seed = 100


def f(x):
    return 0


triangles = generate_triangles(
    map_size, f, min_width, max_width, ship_radius, number_of_triangles, color, seed
)
print("CREATED " + str(len(triangles)) + " TRIANGLES")

for triangle in triangles:
    draw_triangle(d, triangle, (0, 0, 255))

for x in range(0, map_size[0]):
    y = int(map_size[1] / 2 - f(x))
    if 0 < y and y < map_size[1]:
        pixels[x, y] = (0, 0, 0)

img.show()
"""
