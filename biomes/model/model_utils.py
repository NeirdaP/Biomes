def make_name_unique(name, data):
    """
    Checks all keys of 'data' to see if 'name' already exists, if so makes it unique
    Args:
        name (str): name to make unique
        data (dict): data of names already contained in model
    Returns:
        unique name
    """
    unique_name = name[:]
    i = 1
    while unique_name in data.keys():
        unique_name = name + str(i)
        i += 1

    return unique_name
