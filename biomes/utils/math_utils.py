import math


def bool_to_string(boolean):
    """
    Converts True to "1" and False to "0"
    Args:
        boolean: True or False
    Returns:
        String
    """
    if boolean:
        return "1"
    else:
        return "0"


def string_to_bool(string):
    """
    Converts "1" to True and "0" to False
    :Returns:     value
    :rtype: bool
    """
    return string == "1"


def degrees_to_radians(degrees, decimals=2):
    """
    Converts radian to degree
    float or list[float or str] degrees: degrees to convert to degrees
    int decimals: number of decimals to keep
    :Returns: radians
    :rtype: :rtype: float or tuple[float]
    """
    degrees_list = [degrees]
    if isinstance(degrees, (list, tuple)):
        degrees_list = degrees
    radians_list = []
    for degree in degrees_list:
        radians_list.append(round(math.radians(float(degree)), decimals))
    return tuple(radians_list)


def radians_to_degrees(radians, decimals=2):
    """
    Converts degree to radian
    float or list[float or str] radians: radians to convert to degrees
    int decimals: number of decimals to keep
    :Returns: degrees
    :rtype: float or tuple[float]
    """
    radians_list = [radians]
    if isinstance(radians, (list, tuple)):
        radians_list = radians
    degrees_list = []
    for radian in radians_list:
        degrees_list.append(round(math.degrees(float(radian)), decimals))
    return tuple(degrees_list)