import numpy as np
import math

def compute_partial_derivatives(func_name: str, point: tuple[float, ...]) -> tuple[float, ...]:
    """
    Compute partial derivatives of multivariable functions.
    
    Args:
        func_name: Function identifier
            'poly2d': f(x,y) = x²y + xy²
            'exp_sum': f(x,y) = e^(x+y)
            'product_sin': f(x,y) = x·sin(y)
            'poly3d': f(x,y,z) = x²y + yz²
            'squared_error': f(x,y) = (x-y)²
        point: Point (x, y) or (x, y, z) at which to evaluate
    
    Returns:
        Tuple of partial derivatives (∂f/∂x, ∂f/∂y, ...) at point
    """
    x = point[0]
    y = point[1]
    z = 0
    if func_name == "poly3d":
        z = point[2]
        xx = (2 * x * y)
        yy = (x * x) + (z * z)
        zz = (2 * y * z)
        return tuple([xx, yy, zz])
    if func_name == "poly2d":
        xx = (2 * x * y) + (y * y)
        yy = (x * x) + (2 * x * y)
        return tuple([xx, yy])
    if func_name == "exp_sum":
        xx = math.exp(x + y)
        yy = math.exp(x + y)
        return tuple([xx, yy])
    if func_name == "product_sin":
        xx = math.sin(y)
        yy = x * math.cos(y)
        return tuple([xx, yy])
    if func_name == "squared_error":
        xx = 2 * (x - y)
        yy = 2 * (x - y) * (-1)
        return tuple([xx, yy])