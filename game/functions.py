import math
import random
from utils import types


def get_function_type(level):
    if level == "constant":
        return types.FunctionType("polynomial", 0)
    elif level == "linear":
        return types.FunctionType("polynomial", 1)
    elif level == "polynomial":
        return types.FunctionType("polynomial", random.randint(2, 6))


def Bernstein_basis_vector_function(degree, index):
    def f(x):
        return math.comb(degree, index) * (x ** (index)) * ((1 - x) ** (degree - index))

    return f


def Bernstein_polynomial_function(degree, max_input, lower_limit, upper_limit):
    middle_of_range = int((lower_limit + upper_limit) / 2)
    Bernstein_basis_vector_functions = []
    control_values = [0]
    for index in range(0, degree):
        Bernstein_basis_vector_functions.append(
            Bernstein_basis_vector_function(degree, index)
        )
    for index in range(0, degree - 1):
        if control_values[-1] <= middle_of_range:
            control_values.append(random.randint(middle_of_range, upper_limit))
        else:
            control_values.append(random.randint(lower_limit, middle_of_range))
    print("control_values:", control_values)

    def f(x):
        sum = 0
        for index in range(0, degree):
            sum = sum + control_values[index] * Bernstein_basis_vector_functions[index](
                x / max_input
            )
        return sum

    return f


def get_function_for_level(function_type, map_size):
    """Return the function required to generate the given type of level."""
    if function_type.function_type == "polynomial":
        if function_type.degree == 0:
            constant = random.randint(-int(0.4 * map_size[1]), int(0.4 * map_size[1]))

            def f(x):
                return constant

        elif function_type.degree == 1:

            slope = random.uniform(-1, 1)
            while abs(slope) <= 0.1:
                slope = random.uniform(-1, 1)
            intercept = random.randint(-int(0.3 * map_size[1]), int(0.3 * map_size[1]))
            slope, intercept = 0.5, -30

            def f(x):
                return slope * x + intercept

        else:
            degree = function_type.degree
            max_input = int(0.95 * map_size[0])
            lower_limit = int(-0.95 * map_size[1])
            upper_limit = int(0.95 * map_size[1])
            # return Bernstein_polynomial_function(
            #    degree, max_input, lower_limit, upper_limit
            # )

            def f(x):
                return (
                    0 * ((x / 2560) ** 0) * ((1 - (x / 2560)) ** 4)
                    + 192 * ((x / 2560) ** 1) * ((1 - (x / 2560)) ** 3)
                    - 6312 * ((x / 2560) ** 2) * ((1 - (x / 2560)) ** 2)
                    + 2724 * ((x / 2560) ** 3) * ((1 - (x / 2560)) ** 1)
                )
                # return x**2 + 2 * x + 1

    elif level == "trigonometric":

        def f(x):
            # return 0.15 * map_size[1] * math.sin(math.pi * x / 180)
            return (x - map_size[0] / 2) * 0.5 * math.sin(0.01 * x)

    elif level == "exponential":

        def f(x):
            return 15 ** (x / 800)

    elif level == "step":

        def f(x):
            return 30 * int(x / 100)

    return f
