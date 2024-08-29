import maya.cmds as cmds


def import_file(file_path, group=None):
    group_reference = False
    if group:
        group_reference = True
    return cmds.file(file_path, i=True, gr=group_reference, gn=group)


def get_maya_version():
    return cmds.about(v=True)


def load_plugin(name, quiet=True):
    cmds.loadPlugin(name, quiet=quiet)


def make_object_path_unique(object_path):
    """
    Makes the given dag path unique
    If a corresponding mesh exists at that location, renames it and redo the process
    Args:
        object_path (str): object dag path
    Returns:
        (str): new object path
    """
    import re
    if not cmds.objExists(object_path):
        return object_path

    parent_path = object_path.split("|")[:-1]
    base_name = object_path.split("|")[-1]
    regex = r"(\w+)(\d*)$"
    match = re.match(regex, base_name)
    start_string = match.group(1)
    last_int = match.group(2)
    if not last_int:
        last_int = 0
    else:
        last_int = int(last_int)
    last_int += 1
    new_base_name = start_string + str(last_int)
    object_path = "|".join(parent_path) + "|" + new_base_name
    return make_object_path_unique(object_path)


def ensure_group_exists(group_path):

    group = MayaDag(group_path)

    if not group.exists():
        root = group[1]  # first one is '' (the world)
        if not root.exists():
            cmds.group(name=root, world=True, empty=True)
        parent = root
        path = parent
        for name in group[2:]:
            path = parent | name
            if not path.exists():
                cmds.group(name=path[-1], parent=parent, empty=True)
            parent = path
        while path:
            for attr in ('tx', 'ty', 'tz', 'rx', 'ry', 'rz', 'sx', 'sy', 'sz'):
                cmds.setAttr(path + '.' + attr, lock=True)
            path = path.parent()


def get_main_window():
    from maya import OpenMayaUI as omui
    from qtpy import QtWidgets
    from shiboken2 import wrapInstance

    maya_main_window_pointer = omui.MQtUtil.mainWindow()
    maya_window = wrapInstance(int(maya_main_window_pointer), QtWidgets.QWidget)

    return maya_window


def get_available_cameras():
    cameras = cmds.ls(type="camera")
    return [cmds.listRelatives(camera, p=True)[0] for camera in cameras]


def get_selected_textures():
    """
    Gets the selected textures files
    """
    return cmds.ls(sl=True, l=True, type="file")


def get_selected_meshes():
    """
    Gets the selected meshes
    If a transform is selected, gets all of the meshes it contains recursively
    Returns:
        (list[str]): list of selected meshes
    """
    selection = cmds.ls(sl=True, l=True)
    meshes = []
    for obj in selection:
        if cmds.objectType(obj) == "mesh":
            meshes.append(obj)
        shape_transforms = set()
        for child in cmds.listRelatives(obj, ad=True, f=True) or []:
            if cmds.objectType(child) == "mesh":
                transform = cmds.listRelatives(child, p=True, f=True)
                if transform:
                    shape_transforms.update(transform)
        for shape_transform in shape_transforms:
            meshes.append(cmds.listRelatives(shape_transform, s=True, f=True)[0])
    return meshes


def get_message_values_from_node(node_path):
    values = []
    surfaces_attributes = cmds.listAttr(node_path, userDefined=True)
    if not surfaces_attributes:
        return values
    for attribute in surfaces_attributes:
        value = get_connected_object_from_message(node_path, attribute)
        if value:
            values.append(value)

    return values


def get_connected_object_from_message(node_path, message_attribute_name):
    connected = cmds.ls(cmds.listConnections("{}.{}".format(node_path, message_attribute_name), s=True), l=True)
    if connected:
        return connected[0]


def get_object_name_from_path(path):
    return path.split("|")[-1].replace(":", "_")


def get_next_available_message_name(node):
    """
    Gets the name of the next available message to create on a node
    Args:
        node: node path
    Returns:
        (str): message name
    """
    message = "object_{}"
    i = 1
    message_attributes = cmds.listAttr(node, userDefined=True) or []
    while message.format(i) in message_attributes:
        i += 1
    return message.format(i)


def get_message_attribute_from_value(node_path, value):
    attributes = cmds.listAttr(node_path, userDefined=True)
    if not attributes:
        return

    for attribute in attributes:
        if get_connected_object_from_message(node_path, attribute) == value:
            return attribute
