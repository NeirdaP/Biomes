import os

from qtpy import QtGui
from .. import icons
from .. import plugins


def get_icon(name):
    icon_path = get_icon_path(name)

    return QtGui.QIcon(icon_path)


def get_icon_path(name):
    icons_folder_path = os.path.dirname(icons.__file__)
    return os.path.join(icons_folder_path, name).replace("\\", "/")


def get_icons_folder_path():
    return os.path.dirname(icons.__file__).replace("\\", "/")


def get_plugins_folder_path():
    return os.path.dirname(plugins.__file__).replace("\\", "/")
