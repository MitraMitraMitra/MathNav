import copy
from utils import constants, types
from PIL import Image, ImageDraw


class Animation:
    def __init__(self, child_animations=None):
        self.finished_running = False
        self.child_animations = child_animations

    def draw_next_frame(self):
        for animation in self.child_animations:
            if not animation.finished_running:
                return animation.draw_next_frame()
        self.finished_running = True


class FadeToColorAnimation(Animation):

    def __init__(self, initial_image, color, fade_step):
        self.initial_image = initial_image
        self.current_opacity = 0
        self.target_image = Image.new(
            "RGBA",
            (initial_image.size[0], initial_image.size[1]),
            (color[0], color[1], color[2], self.current_opacity),
        )
        self.fade_step = fade_step
        super().__init__()

    def draw_next_frame(self):
        if self.current_opacity < 255:
            self.current_opacity = min(self.current_opacity + self.fade_step, 255)
            self.target_image.putalpha(self.current_opacity)
        else:
            self.finished_running = True
        return Image.alpha_composite(self.initial_image, self.target_image)


class MoveSpaceship(Animation):

    def __init__(self, initial_image, spaceship_color, spaceship_radius, f):
        self.initial_image = initial_image
        self.frame_dimensions = types.ImageDimensions(
            initial_image.size[0], initial_image.size[1]
        )
        self.spaceship_color = spaceship_color
        self.spaceship_radius = spaceship_radius
        self.f = f
        self.step = max(5, int(0.006 * initial_image.size[0]))
        self.current_x_coordinate = 0
        self.end_x_coordinate = self.frame_dimensions.width + self.spaceship_radius
        self.last_frame = None
        super().__init__()

    def draw_next_frame(self):
        if self.current_x_coordinate < self.end_x_coordinate:
            y_coordinate = int(
                self.frame_dimensions.height / 2 - self.f(self.current_x_coordinate)
            )
            img = copy.deepcopy(self.initial_image)
            d = ImageDraw.Draw(img)
            spaceship_corners = (
                (
                    self.current_x_coordinate - self.spaceship_radius,
                    y_coordinate - self.spaceship_radius,
                ),
                (
                    self.current_x_coordinate + self.spaceship_radius,
                    y_coordinate + self.spaceship_radius,
                ),
            )
            d.ellipse(
                spaceship_corners,
                fill=self.spaceship_color,
                outline=self.spaceship_color,
            )
            self.current_x_coordinate = min(
                self.current_x_coordinate + self.step, self.end_x_coordinate
            )
            self.last_frame = img
            return img
        else:
            self.finished_running = True

        return self.last_frame
