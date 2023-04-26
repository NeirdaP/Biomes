from qtpy import QtWidgets

from biomes.ui.ui_assets_settings import AssetsSettings
from biomes.ui.ui_scattering_settings import ScatteringSettings
from biomes.ui.ui_transforms_settings import TransformsSettings


class LayerSettings(QtWidgets.QTabWidget):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window
        self.assets_tab = AssetsSettings(self.controller, self.main_window)
        self.scattering_tab = ScatteringSettings(self.controller, self.main_window)
        self.transforms_tab = TransformsSettings(self.controller, self.main_window)
        self.addTab(self.assets_tab, "Assets")
        self.addTab(self.scattering_tab, "Scattering")
        self.addTab(self.transforms_tab, "Transforms")

    def update_view(self):
        current_biome = self.main_window.get_current_biome()
        current_layer = self.main_window.get_current_layer()

        if not current_biome or not current_layer:
            self.setEnabled(False)
            self.assets_tab.assets_table.setRowCount(0)
            return
        self.setEnabled(True)
        for widget in [self.assets_tab, self.scattering_tab, self.transforms_tab]:
            widget.update_view()





