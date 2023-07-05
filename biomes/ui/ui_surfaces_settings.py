from qtpy import QtWidgets

from biomes.ui.biomes_widgets import SettingsWidget
from biomes.ui.ui_table import TableWithButtons, BaseButton, NameItem
from biomes.utils import utils


class SurfaceStateCheckbox(QtWidgets.QCheckBox):
    def __init__(self, controller, main_window, checked=False, parent=None):
        super().__init__(parent)
        self.parent = parent
        self.controller = controller
        self.setChecked(checked)
        self.main_window = main_window

        self.setObjectName("SurfaceStateCheckbox")
        self.toggled.connect(self.surface_state_changed)

        self.handle_tooltip()

    def handle_tooltip(self):
        if self.isChecked():
            self.setToolTip(self.checked_tooltip())
        else:
            self.setToolTip(self.unchecked_tooltip())

    def surface_state_changed(self):
        self.handle_tooltip()
        self._surface_state_changed()

    def _surface_state_changed(self):
        raise NotImplementedError

    def get_related_item_name(self):
        for row in range(self.parent.rowCount()):
            if self.parent.cellWidget(row, 1) is self:
                return self.parent.item(row, 0).text()

    def checked_tooltip(self):
        return "Set Additive/Subtractive<br>" \
               "Current: <font color='green'>Additive</font>"

    def unchecked_tooltip(self):
        return "Set Additive/Subtractive<br>" \
               "Current: <font color='red'>Subtractive</font>"


class LayerSurfaceStateCheckbox(SurfaceStateCheckbox):

    def _surface_state_changed(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        surface_name = self.get_related_item_name()
        if self.isChecked():
            self.controller.set_layer_surface_additive(biome_name, layer_name, surface_name)
        else:
            self.controller.set_layer_surface_subtractive(biome_name, layer_name, surface_name)


class BiomeSurfaceStateCheckbox(SurfaceStateCheckbox):
    def _surface_state_changed(self):
        biome_name = self.main_window.get_current_biome()
        surface_name = self.get_related_item_name()
        if self.isChecked():
            self.controller.set_biome_surface_additive(biome_name, surface_name)
        else:
            self.controller.set_biome_surface_subtractive(biome_name, surface_name)


class SurfacesTable(TableWithButtons):

    def __init__(self, controller, main_window, parent=None):
        super().__init__(controller, main_window, parent)
        self.table.setColumnWidth(1, 20)
        self.layout().insertItem(1, QtWidgets.QSpacerItem(50, 0, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum))

    def remove_icon(self):
        return utils.get_icon("remove_surface.png")

    def add_icon(self):
        return utils.get_icon("add_surface.png")

    def add_tooltip(self):
        return "Add Surface"

    def remove_tooltip(self):
        return "Remove Surface"


class LayerSurfacesTable(SurfacesTable):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(controller, main_window, parent)
        self.surface_settings = LayerSurfaceSettingsDialog(controller, main_window, parent=self)
        self.surface_settings_button = LayerSurfaceSettingsButton(self.controller, self.main_window)
        self.buttons.layout().insertWidget(0, self.surface_settings_button)

    def row_items(self):
        return [NameItem, LayerSurfaceStateCheckbox]

    def _get_data(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        rows_data = []
        if not biome_name or not layer_name:
            return rows_data
        layer_surfaces_data = self.controller.get_layer_surfaces_data(biome_name, layer_name)

        for surface_name, surface_data in layer_surfaces_data.items():
            checked = True
            if surface_data["type"] == "subtractive":
                checked = False
            rows_data.append([surface_name, checked])

        return rows_data

    def _add(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        self.controller.add_layer_additive_surfaces(biome_name, layer_name)

    def _remove(self, names):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        self.controller.remove_layer_surfaces(biome_name, layer_name, names)


class BiomeSurfacesTable(SurfacesTable):

    def __init__(self, controller, main_window, parent=None):
        super().__init__(controller, main_window, parent)
        self.surface_settings = BiomeSurfaceSettingsDialog(controller, main_window)
        self.surface_settings_button = BiomeSurfaceSettingsButton(self.controller, self.main_window)
        self.buttons.layout().insertWidget(0, self.surface_settings_button)

    def row_items(self):
        return [NameItem, BiomeSurfaceStateCheckbox]

    def _get_data(self):
        biome_name = self.main_window.get_current_biome()
        rows_data = []
        if not biome_name:
            return rows_data
        biome_surfaces_data = self.controller.get_biome_surfaces_data(biome_name)

        for surface_name, surface_data in biome_surfaces_data.items():
            checked = True
            if surface_data["type"] == "subtractive":
                checked = False
            rows_data.append([surface_name, checked])

        return rows_data

    def _add(self):
        biome_name = self.main_window.get_current_biome()
        self.controller.add_biome_additive_surfaces(biome_name)

    def _remove(self, names):
        biome_name = self.main_window.get_current_biome()
        self.controller.remove_biome_surfaces(biome_name, names)


class LayerSurfaceSettingsDialog(QtWidgets.QDialog):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window
        self.setWindowTitle("Layer Surface Settings")
        self.setWindowIcon(utils.get_icon("settings.png"))

        self.setLayout(QtWidgets.QVBoxLayout())
        self.surface_settings = SurfaceSettings(self.controller, self.main_window, parent=self)

        self.layout().addWidget(self.surface_settings)


class BiomeSurfaceSettingsDialog(QtWidgets.QDialog):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window
        self.setWindowTitle("Biome Surface Settings")
        self.setWindowIcon(utils.get_icon("settings.png"))

        self.setLayout(QtWidgets.QVBoxLayout())
        self.surface_settings = SurfaceSettings(self.controller, self.main_window, parent=self)

        self.layout().addWidget(self.surface_settings)


class LayerSurfacesSettings(QtWidgets.QWidget):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.setLayout(QtWidgets.QVBoxLayout())

        self.layer_surfaces_table = LayerSurfacesTable(controller, main_window)
        self.layout().addWidget(self.layer_surfaces_table)

    def update_view(self):
        self.layer_surfaces_table.update_view()


class BiomeSurfacesSettings(QtWidgets.QWidget):

    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.setLayout(QtWidgets.QVBoxLayout())

        self.biome_surfaces_table = BiomeSurfacesTable(controller, main_window)
        self.layout().addWidget(self.biome_surfaces_table)

    def update_view(self):
        self.biome_surfaces_table.update_view()


class SurfaceSettings(SettingsWidget):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(controller, main_window, parent)

        self.add_collapsible_group("Falloff", checkable=True)


class LayerSurfaceSettingsButton(BaseButton):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window
        self.setIcon(utils.get_icon("surface_settings.png"))
        self.setToolTip("Surface settings")
        self.clicked.connect(self._show_layer_surface_settings)

    def _show_layer_surface_settings(self):
        self.main_window.show_layer_surface_settings()


class BiomeSurfaceSettingsButton(BaseButton):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window
        self.setIcon(utils.get_icon("surface_settings.png"))
        self.setToolTip("Surface settings")
        self.clicked.connect(self._show_biome_surface_settings)

    def _show_biome_surface_settings(self):
        self.main_window.show_biome_surface_settings()


