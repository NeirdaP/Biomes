import shiboken2

from qtpy import QtWidgets, QtCore

import maya.cmds as cmds
from maya import OpenMayaUI as omui
import importlib
import pkgutil


def show_biomes_for_maya():

    from biomes.ui.ui_biomes_window import MainWindow
    from biomes.controller.maya.biomes_controller import MayaBiomesController

    maya_controller = MayaBiomesController()
    biomes_window = MainWindow(maya_controller)
    maya_controller.set_view(biomes_window)
    dock(biomes_window)


def dock(widget, width=300, height=650, title=""):
    """
    Creates a workspaceControl based on the given object name, that will make the widget dockable
    The workspaceControl will save it's position and where it's docked automatically.
    QtWidgets.QWidget widget: widget to dock
    int width: initial width of dock window
    int height: initial height of dock window
        title: dock window title
    """
    control_name = widget.windowTitle() + "WorkspaceControl"
    if not title:
        title = widget.windowTitle()
    if cmds.workspaceControl(control_name, q=True, exists=True):
        cmds.workspaceControl(control_name, e=True, close=True)
        cmds.deleteUI(control_name, control=True)

    dock_control = cmds.workspaceControl(
        control_name,
        initialWidth=width,
        initialHeight=height,
        label=title
    )

    control_pointer = omui.MQtUtil.findControl(dock_control)
    control_widget = shiboken2.wrapInstance(int(control_pointer), QtWidgets.QWidget)
    control_widget.setAttribute(QtCore.Qt.WA_DeleteOnClose)
    widget.setParent(control_widget)

    control_widget.layout().addWidget(widget)

    # Set dock window icon
    dock_window_pointer = omui.MQtUtil.findWindow(control_name)
    if not dock_window_pointer:
        return
    dock_window_widget = shiboken2.wrapInstance(int(dock_window_pointer), QtWidgets.QWidget)
    dock_window_widget.setWindowIcon(widget.windowIcon())


def reload_modules():
    modules = import_modules_recursively("biomes")
    for module in modules.values():
        importlib.reload(module)

def import_modules_recursively(package, recursive=True):
    """
    Import all submodules of a module, recursively, including subpackages
    :param recursive: bool
    :param package: package (name or actual module)
    :type package: str | module
    :rtype: dict[str, types.ModuleType]
    """
    if isinstance(package, str):
        try:
            package = importlib.import_module(package)
        except ModuleNotFoundError:
            # Skip unknown packages like cmds
            pass
    results = {}
    for loader, name, is_pkg in pkgutil.walk_packages(package.__path__):
        full_name = package.__name__ + '.' + name
        try:
            results[full_name] = importlib.import_module(full_name)
        except ModuleNotFoundError:
            # Skip unknown packages like cmds
            continue
        if recursive and is_pkg:
            results.update(import_modules_recursively(full_name))
    return results

