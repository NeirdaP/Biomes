from qtpy import QtCore
from biomes.ui.biomes_widgets import SettingsWidget


class TransformsSettings(SettingsWidget):

    def __init__(self, controller, main_window, parent=None):
        super().__init__(controller, main_window, parent)
        self.translate_group = self.add_group("Translate", checkable=True)
        self.translate_min = self.translate_group.add_vector_3("Min")
        self.translate_max = self.translate_group.add_vector_3("Max")
        self.rotate_group = self.add_group("Rotate", checkable=True)
        self.rotate_min = self.rotate_group.add_vector_3("Min")
        self.rotate_max = self.rotate_group.add_vector_3("Max")
        self.scale_group = self.add_group("Scale", checkable=True)
        self.scale_min = self.scale_group.add_float("Min")
        self.scale_max = self.scale_group.add_float("Max")

        self.translate_group.toggled.connect(self._translate_enabled_changed)
        self.translate_min.value_changed.connect(self._translate_min_changed)
        self.translate_max.value_changed.connect(self._translate_max_changed)

        self.rotate_group.toggled.connect(self._rotate_enabled_changed)
        self.rotate_min.value_changed.connect(self._rotate_min_changed)
        self.rotate_max.value_changed.connect(self._rotate_max_changed)

        self.scale_group.toggled.connect(self._scale_enabled_changed)
        self.scale_min.editingFinished.connect(self._scale_min_changed)
        self.scale_max.editingFinished.connect(self._scale_max_changed)

    def update_view(self):
        current_biome = self.main_window.get_current_biome()
        current_layer = self.main_window.get_current_layer()
        if not current_biome or not current_layer:
            self.setEnabled(False)
            return

        self.setEnabled(True)
        transforms_data = self.controller.get_transforms_data(
            current_biome,
            current_layer,
        )
        self.set_data(transforms_data)

    def set_data(self, transforms_data):
        translate_data = transforms_data["translate"]
        rotate_data = transforms_data["rotate"]
        scale_data = transforms_data["scale"]

        self.translate_group.setChecked(translate_data["enabled"])
        self.translate_min.set_vector(translate_data["translate_min"])
        self.translate_max.set_vector(translate_data["translate_max"])

        self.rotate_group.setChecked(rotate_data["enabled"])
        self.rotate_min.set_vector(rotate_data["rotate_min"])
        self.rotate_max.set_vector(rotate_data["rotate_max"])

        self.scale_group.setChecked(scale_data["enabled"])
        self.scale_min.setText(scale_data["scale_min"])
        self.scale_max.setText(scale_data["scale_max"])

    def _translate_enabled_changed(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        data = self.controller.get_layer_translate_enabled(biome_name, layer_name)
        if self.translate_group.isChecked() == data:
            return
        self.controller.set_layer_translate_enabled(
            biome_name,
            layer_name,
            self.translate_group.isChecked()
        )

    def _translate_min_changed(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        data = self.controller.get_layer_translate_min(biome_name, layer_name)
        if self.translate_min.get_vector() == data:
            return

        self.controller.set_layer_translate_min(
            biome_name,
            layer_name,
            self.translate_min.get_vector()
        )

    def _translate_max_changed(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        data = self.controller.get_layer_translate_max(biome_name, layer_name)
        if self.translate_max.get_vector() == data:
            return

        self.controller.set_layer_translate_max(
            biome_name,
            layer_name,
            self.translate_max.get_vector()
        )

    def _rotate_enabled_changed(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        data = self.controller.get_layer_rotate_enabled(biome_name, layer_name)
        if self.rotate_group.isChecked() == data:
            return

        self.controller.set_layer_rotate_enabled(
            biome_name,
            layer_name,
            self.rotate_group.isChecked()
        )

    def _rotate_min_changed(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        data = self.controller.get_layer_rotate_min(biome_name, layer_name)
        if self.rotate_min.get_vector() == data:
            return

        self.controller.set_layer_rotate_min(
            biome_name,
            layer_name,
            self.rotate_min.get_vector()
        )

    def _rotate_max_changed(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        data = self.controller.get_layer_rotate_max(biome_name, layer_name)
        if self.rotate_max.get_vector() == data:
            return

        self.controller.set_layer_rotate_max(
            biome_name,
            layer_name,
            self.rotate_max.get_vector()
        )

    def _scale_enabled_changed(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        data = self.controller.get_layer_scale_enabled(biome_name, layer_name)
        if self.scale_group.isChecked() == data:
            return

        self.controller.set_layer_scale_enabled(
            biome_name,
            layer_name,
            self.scale_group.isChecked()
        )

    def _scale_min_changed(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        data = self.controller.get_layer_scale_min(biome_name, layer_name)
        if self.scale_min.text() == data:
            return

        self.controller.set_layer_scale_min(
            biome_name,
            layer_name,
            self.scale_min.text()
        )

    def _scale_max_changed(self):
        biome_name = self.main_window.get_current_biome()
        layer_name = self.main_window.get_current_layer()
        data = self.controller.get_layer_scale_max(biome_name, layer_name)
        if self.scale_max.text() == data:
            return

        self.controller.set_layer_scale_max(
            biome_name,
            layer_name,
            self.scale_max.text()
        )

