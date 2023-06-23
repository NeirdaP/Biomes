from qtpy import QtWidgets

from biomes.ui.biomes_widgets import SettingsWidget
from biomes.ui.ui_table import TableWithButtons
from biomes.utils import utils


class LayerSurfaces(TableWithButtons):

    def _get_data(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        return self.controller.get_layer_surfaces_data(biome_name, layer_name)

    def _add(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        self.controller.add_layer_surfaces(biome_name, layer_name)

    def _remove(self, names):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        self.controller.remove_layer_surfaces(biome_name, layer_name, names)

    def remove_icon(self):
        return utils.get_icon("remove_surface.png")

    def add_icon(self):
        return utils.get_icon("add_surface.png")

    def add_tooltip(self):
        return "Add Surface"

    def remove_tooltip(self):
        return "Remove Surface"


class SurfacesSettings(SettingsWidget):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(controller, main_window, parent)

        self.surfaces = LayerSurfaces(controller, main_window)
        self.layout().addWidget(self.surfaces)

    def update_view(self):
        self.surfaces.update_view()

