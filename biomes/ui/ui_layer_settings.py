from qtpy import QtWidgets, QtCore, QtGui

from biomes.ui.ui_assets_settings import AssetsSettings
from biomes.ui.ui_scattering_settings import ScatteringSettings
from biomes.ui.ui_transforms_settings import TransformsSettings
from biomes.ui.ui_arnold_settings import ArnoldSettings


class LayerSettings(QtWidgets.QTabWidget):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window
        self.assets_settings = AssetsSettings(self.controller, self.main_window)

        self.scattering_settings = ScatteringSettings(self.controller, self.main_window)
        scattering_tab = QtWidgets.QScrollArea()
        scattering_tab.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        scattering_tab.setWidgetResizable(True)
        scattering_tab.setWidget(self.scattering_settings)

        self.transforms_settings = TransformsSettings(self.controller, self.main_window)
        transforms_tab = QtWidgets.QScrollArea()
        transforms_tab.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        transforms_tab.setWidgetResizable(True)
        transforms_tab.setWidget(self.transforms_settings)

        self.arnold_settings = ArnoldSettings(self.controller, self.main_window)
        arnold_tab = QtWidgets.QScrollArea()
        arnold_tab.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        arnold_tab.setWidgetResizable(True)
        arnold_tab.setWidget(self.arnold_settings)

        self.addTab(self.assets_settings, "Assets")
        self.addTab(scattering_tab, "Scattering")
        self.addTab(transforms_tab, "Transforms")
        self.addTab(arnold_tab, "Arnold")

    def update_view(self):
        current_biome = self.main_window.get_current_biome()
        current_layer = self.main_window.get_current_layer()

        if not current_biome or not current_layer:
            self.setEnabled(False)
            self.assets_settings.assets_table.setRowCount(0)
            return
        self.setEnabled(True)
        for widget in [
            self.assets_settings,
            self.scattering_settings,
            self.transforms_settings,
            self.arnold_settings
        ]:
            widget.update_view()





