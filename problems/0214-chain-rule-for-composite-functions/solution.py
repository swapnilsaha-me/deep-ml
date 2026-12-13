import numpy as np
import math

def compute_direct(functions: list[str], x: float) -> float:
    if len(functions) == 0:
        return x
    func = functions.pop(0)
    ret = 1
    if func == "square":
        temp = compute_direct(functions.copy(), x)
        ret = temp * temp;
    elif func == "sin":
        ret = math.sin(compute_direct(functions.copy(), x))
    elif func == "exp":
        ret = math.exp(compute_direct(functions.copy(), x))
    elif func == "log":
        ret = math.log(compute_direct(functions.copy(), x))
    # print("---> ", func, " == ", ret)
    return ret;

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    """
    Compute derivative of composite functions using chain rule.
    
    Args:
        functions: List of function names (applied right to left)
                  Available: 'square', 'sin', 'exp', 'log'
        x: Point at which to evaluate derivative
    
    Returns:
        Derivative value at x
    
    Example:
        ['sin', 'square'] represents sin(x²)
        ['exp', 'sin', 'square'] represents exp(sin(x²))
    """
    res = 1
    while (len(functions) > 0):
        func = functions.pop(0)
        ret = 1
        if (func == "square"):
            ret = 2 * compute_direct(functions.copy(), x)
        elif (func == "sin"):
            ret = math.cos(compute_direct(functions.copy(), x))
        elif (func == "exp"):
            ret = math.exp(compute_direct(functions.copy(), x))
        elif (func == "log"):
            ret = 1 / compute_direct(functions.copy(), x)
        res = ret * res
    return res