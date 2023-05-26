import sys
import os


def setup_environment():
    biomes_module_path = os.path.dirname(os.path.dirname(__file__)).replace("\\", "/")
    if biomes_module_path not in sys.path:
        sys.path.append(biomes_module_path)


def show_biomes_for_maya():

    from biomes.controller.maya import maya_utils
    from biomes.ui.ui_biomes_window import MainWindow
    from biomes.ui.biomes_widgets import MessageBox
    from biomes.ui.maya import dock
    from biomes.controller.maya.maya_controller import MayaController

    success = MayaController.initialize_plugin()
    if not success:
        maya_window = maya_utils.get_main_window()
        message_box = MessageBox(title="Biomes Install",
                                 text="Bifrost already in use, please restart in order to install Biomes correctly",
                                 parent=maya_window)
        message_box.show()
        return
    maya_controller = MayaController()
    biomes_window = MainWindow(maya_controller)
    maya_controller.set_view(biomes_window)
    main_window = maya_utils.get_main_window()

    biomes_windows = main_window.findChildren(dock.MayaDock)
    if biomes_windows:
        for window in biomes_windows:
            window.close()
    maya_dock = dock.MayaDock(biomes_window)
    maya_dock.show_dock()


def reload_modules():
    from importlib import reload
    from biomes.utils import utils
    from biomes.controller.maya import maya_controller, maya_utils, bifrost_utils
    from biomes.model import biomes_model
    from biomes.ui.maya import dock
    from biomes.ui import ui_biomes_window, ui_biomes, ui_layers, ui_layer_settings, biomes_widgets, biomes_css, \
        ui_assets_settings, ui_scattering_settings, ui_transforms_settings, ui_arnold_settings
    modules = [utils, maya_controller, maya_utils, biomes_model, ui_biomes, ui_biomes_window, ui_layers,
               ui_layer_settings, biomes_css, biomes_widgets, bifrost_utils, ui_assets_settings,
               ui_scattering_settings, ui_transforms_settings, ui_arnold_settings, dock]

    for module in modules:
        reload(module)


