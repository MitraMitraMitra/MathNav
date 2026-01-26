import math
import random


def get_function_for_level(level, map_size):
    """Return the function required to generate the given type of level."""
    if level == "constant":

        constant = random.randint(-int(0.3 * map_size[1]), int(0.3 * map_size[1]))

        def f(x):
            return constant

    elif level == "linear":

        slope = random.uniform(-1, 1)
        while abs(slope) <= 0.1:
            slope = random.uniform(-1, 1)
        intercept = random.randint(-int(0.3 * map_size[1]), int(0.3 * map_size[1]))
        slope, intercept = 0.5, -30

        def f(x):
            return slope * x + intercept

    elif level == "polynomial":

        def f(x):
            return x**2 + 2 * x + 1

    elif level == "sin":

        def f(x):
            return 0.15 * map_size[1] * math.sin(math.pi * x / 180)

    elif level == "exponential":

        def f(x):
            return 15 ** (x / 800)

    elif level == "step":

        def f(x):
            return 30 * int(x / 100)

    return f
