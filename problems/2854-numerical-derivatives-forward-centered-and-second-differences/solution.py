import math


def first_derivative(f, x, dx, method="centered"):
    """Forward or centered difference estimate of f'(x), as an unrounded float."""
    if dx <= 0:
        raise ValueError("dx <= 0")
    if not (method == "centered" or method == "forward"):
        raise ValueError("method is not centered or forward")
    if method == "forward":
        return (f(x + dx) - f(x)) / dx
    if method == "centered":
        return (f(x + dx) - f(x - dx)) / (2 * dx)
    raise ValueError("something went wrong")

def second_derivative(f, x, dx, method="centered"):
    """Forward (two steps right) or centered estimate of f''(x), as an unrounded float."""
    if dx <= 0:
        raise ValueError("dx <= 0")
    if not (method == "centered" or method == "forward"):
        raise ValueError("method is not centered or forward")
    if method == "forward":
        return (f(x + 2 * dx) - 2 * f(x + dx) + f(x)) / (dx * dx)
    if method == "centered":
        return (f(x + dx) - 2 * f(x) + f(x - dx)) / (dx * dx)
    raise ValueError("something went wrong")

def observed_order(f, x, exact, dx, method="centered", derivative=1):
    """log2 of the error ratio between steps dx and dx/2, rounded to 2 decimals; None if the method is exact."""
    if dx <= 0:
        raise ValueError("dx <= 0")
    if not (method == "centered" or method == "forward"):
        raise ValueError("method is not centered or forward")
    if not (derivative == 1 or derivative == 2):
        raise ValueError("derivative is neither 1 nor 2")
    if derivative == 1:
        e1 = math.fabs(first_derivative(f, x, dx, method) - exact)
        e2 = math.fabs(first_derivative(f, x, dx / 2, method) - exact)
        if e1 < 1e-9 or e2 < 1e-9:
            return None
        return round(math.log2(e1 / e2), 2)
    if derivative == 2:
        e1 = math.fabs(second_derivative(f, x, dx, method) - exact)
        e2 = math.fabs(second_derivative(f, x, dx / 2, method) - exact)
        if e1 < 1e-9 or e2 < 1e-9:
            return None
        return round(math.log2(e1 / e2), 2)
    raise ValueError("something went wrong")