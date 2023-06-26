from qtpy import QtWidgets

from biomes.ui.biomes_widgets import SettingsWidget
from biomes.ui.ui_table import TableWithButtons, BaseButton, NameItem
from biomes.utils import utils


class SurfaceStateCheckbox(QtWidgets.QCheckBox):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window

        self.setObjectName("SurfaceStateCheckbox")
        self.toggled.connect(self._surface_state_changed)

    def _surface_state_changed(self):
        raise NotImplementedError


class LayerSurfaceStateCheckBox(SurfaceStateCheckbox):

    def _surface_state_changed(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        surface_name = self.get_surface_name_from_state_check_box()


class SurfacesTable(TableWithButtons):

    def __init__(self, controller, main_window, parent=None):
        super().__init__(controller, main_window, parent)
        self.table.setColumnWidth(1, 20)

    def remove_icon(self):
        return utils.get_icon("remove_surface.png")

    def add_icon(self):
        return utils.get_icon("add_surface.png")

    def add_tooltip(self):
        return "Add Surface"

    def remove_tooltip(self):
        return "Remove Surface"

    def row_items(self):
        return [NameItem, SurfaceStateCheckbox]


class LayerSurfaces(SurfacesTable):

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


class SurfacesSettings(SettingsWidget):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(controller, main_window, parent)

        self.surfaces = LayerSurfaces(controller, main_window)
        self.layout().addWidget(self.surfaces)

    def update_view(self):
        self.surfaces.update_view()

