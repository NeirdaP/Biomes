from qtpy import QtWidgets

from biomes.ui.biomes_widgets import SettingsWidget


class MaskSettings(SettingsWidget):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(controller, main_window, parent)

        self.setLayout(QtWidgets.QVBoxLayout())

        self.spatial_gradient_group = self.add_group("Spatial Gradient", checkable=True)
        self.spatial_gradient_cull = self.spatial_gradient_group.add_check_box("Cull")
        self.spatial_gradient_scale = self.spatial_gradient_group.add_check_box("Scale")

        self.spatial_gradient_group.toggled.connect(self._spatial_gradient_changed)
        self.spatial_gradient_cull.toggled.connect(self._spatial_gradient_cull_changed)
        self.spatial_gradient_scale.toggled.connect(self._spatial_gradient_scale_changed)

    def set_data(self, mask_data):
        self.spatial_gradient_group.setChecked(mask_data["spatial_gradient"])
        self.spatial_gradient_cull.setChecked(mask_data["spatial_gradient_cull"])
        self.spatial_gradient_scale.setChecked(mask_data["spatial_gradient_scale"])

    def update_view(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        mask_data = self.controller.get_mask_data(biome_name, layer_name)
        self.set_data(mask_data)

    def _spatial_gradient_changed(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        value = self.spatial_gradient_group.isChecked()

        if value == self.controller.get_spatial_gradient(biome_name, layer_name):
            return

        self.controller.set_spatial_gradient(biome_name, layer_name, value)

    def _spatial_gradient_cull_changed(self):

        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        value = self.spatial_gradient_cull.isChecked()

        if value == self.controller.get_spatial_gradient_cull(biome_name, layer_name):
            return

        self.controller.set_spatial_gradient_cull(biome_name, layer_name, value)

    def _spatial_gradient_scale_changed(self):

        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        value = self.spatial_gradient_scale.isChecked()

        if value == self.controller.get_spatial_gradient_scale(biome_name, layer_name):
            return

        self.controller.set_spatial_gradient_scale(biome_name, layer_name, value)




