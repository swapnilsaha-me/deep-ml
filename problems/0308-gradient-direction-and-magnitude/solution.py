import numpy as np
import math

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    sum = 0
    for x in gradient:
        sum = (sum + (x * x))
    magnitude = math.sqrt(sum)
    ret = {}
    if magnitude == 0:
        ret["magnitude"] = magnitude
        ret["direction"] = [0 * x for x in gradient]
        ret["descent_direction"] = [0 * x for x in gradient]
        return ret
    ret["magnitude"] = magnitude
    ret["direction"] = [x / magnitude for x in gradient]
    ret["descent_direction"] = [- x / magnitude for x in gradient]
    return ret
    