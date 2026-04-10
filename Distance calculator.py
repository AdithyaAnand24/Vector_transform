import math

def dist(a, b):
    """
    Computes the Euclidean distance between two points in n-dimensional space.

    The function safely handles many invalid inputs (None, strings,
    non-iterables, mismatched dimensions, NaN, infinity, etc.)
    without raising exceptions or printing errors.

    Args:
        a (iterable): Coordinates of the first point.
        b (iterable): Coordinates of the second point.

    Returns:
        float | None: Euclidean distance if inputs are valid,
        otherwise None.
    """

    # Check if either input is None
    if a is None or b is None:
        return None

    # Attempt to convert inputs to lists so they can be indexed
    try:
        a = list(a)
        b = list(b)
    except:
        return None

    # Check dimensional validity
    if len(a) != len(b):
        return None
    elif len(a) == 0:
        return None
    else:
        s = 0.0  # accumulator for squared differences

        # Iterate through each dimension
        for x, y in zip(a, b):

            # Attempt numeric conversion
            try:
                x = float(x)
                y = float(y)
            except:
                return None

            # Reject invalid numbers
            if math.isnan(x) or math.isnan(y):
                return None
            elif math.isinf(x) or math.isinf(y):
                return None
            else:
                # Compute squared difference
                d = y - x
                s += d * d

        # Return final Euclidean distance
        return math.sqrt(s)
print(dist([1,2],[3,4]))
