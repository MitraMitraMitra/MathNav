import math
import random
from utils import types


def get_function_type(level):
    if level == "constant":
        return types.FunctionType("polynomial", 0)
    elif level == "linear":
        return types.FunctionType("polynomial", 1)
    elif level == "trigonometric":
        return types.FunctionType("trigonometric", None)
    elif level == "polynomial":
        return types.FunctionType("polynomial", random.randint(2, 6))


def polynomial_coeff2text(coefficients):
    f_as_list = []
    degree = len(coefficients) - 1
    for power in range(degree, -1, -1):
        coefficient = coefficients[degree - power]
        if abs(coefficient) > 0.0001:
            coefficient_term = bool(coefficient - 1) * str(coefficient)
            power_term = bool(power) * ("x^" + str(power))
            f_as_list.append(
                coefficient_term
                + bool(coefficient_term and power_term) * "*"
                + power_term
            )

    f_as_text = "+".join(f_as_list)
    f_as_text = f_as_text.replace("+-", "-")

    return f_as_text


def bernstein_leading_coeff(control_values, degree):
    n = degree
    return sum(
        control_values[k] * math.comb(n, k) * ((-1) ** (n - k)) for k in range(n + 1)
    )


def pick_last_control_value(control_values, degree, lower_limit, upper_limit):
    n = degree
    # sum of k=0..n-1 contributions
    s = sum(control_values[k] * math.comb(n, k) * ((-1) ** (n - k)) for k in range(n))
    # lead = s + c_n, so avoid c_n = -s
    forbidden = -s

    # choose any integer in range except forbidden
    candidates = [lower_limit, upper_limit, 0, lower_limit + 1, upper_limit - 1]
    for v in candidates:
        if lower_limit <= v <= upper_limit and v != forbidden:
            return v

    # fallback: random until works (should succeed unless range is tiny)
    while True:
        v = random.randint(lower_limit, upper_limit)
        if v != forbidden:
            return v


def bernstein_basis_vector_function(degree, index):
    def f(x):
        return math.comb(degree, index) * (x ** (index)) * ((1 - x) ** (degree - index))

    return f


def bernstein_polynomial_function(degree, max_input, lower_limit, upper_limit):
    middle_of_range = int((lower_limit + upper_limit) / 2)

    bernstein_basis_vector_functions = []
    control_values = [0]
    for index in range(0, degree + 1):
        bernstein_basis_vector_functions.append(
            bernstein_basis_vector_function(degree, index)
        )

    for index in range(0, degree - 1):
        if control_values[-1] <= middle_of_range:
            control_values.append(random.randint(middle_of_range, upper_limit))
        else:
            control_values.append(random.randint(lower_limit, middle_of_range))

    last_control_value = pick_last_control_value(
        control_values, degree, lower_limit, upper_limit
    )
    control_values.append(last_control_value)

    def f(x):
        t = x / max_input
        total = 0.0
        for index in range(0, degree + 1):
            total = total + control_values[index] * bernstein_basis_vector_functions[
                index
            ](t)
        return total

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
            max_input = map_size[0]
            lower_limit = int(-0.95 * map_size[1] / 2)
            upper_limit = int(0.95 * map_size[1] / 2)
            return bernstein_polynomial_function(
                degree, max_input, lower_limit, upper_limit
            )
            """
            def f(x):
                return (
                    0 * ((x / 2560) ** 0) * ((1 - (x / 2560)) ** 4)
                    + 192 * ((x / 2560) ** 1) * ((1 - (x / 2560)) ** 3)
                    - 6312 * ((x / 2560) ** 2) * ((1 - (x / 2560)) ** 2)
                    + 2724 * ((x / 2560) ** 3) * ((1 - (x / 2560)) ** 1)
                )
            # return x**2 + 2 * x + 1
            """
    elif function_type.function_type == "trigonometric":

        def f(x):
            # return 0.15 * map_size[1] * math.sin(math.pi * x / 180)
            return (x - map_size[0] / 2) * 0.5 * math.sin(0.01 * x)

    elif function_type.function_type == "exponential":

        def f(x):
            return 15 ** (x / 800)

    elif function_type.function_type == "step":

        def f(x):
            return 30 * int(x / 100)

    return f
