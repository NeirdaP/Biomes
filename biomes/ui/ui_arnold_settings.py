from qtpy import QtWidgets
from biomes.ui.biomes_widgets import SettingsWidget


class ArnoldSettings(SettingsWidget):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(controller, main_window, parent)
        subdivision_group = self.add_group("Subdivision")
        subdivision_group.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        self.type = subdivision_group.add_combo_box("Type")
        self.iterations = subdivision_group.add_draggable_float("Iterations", multiplier=1, decimals=0)
        self.adaptive_error = subdivision_group.add_draggable_float("Adaptive Error")
        self.adaptive_metric = subdivision_group.add_combo_box("Adaptive Metric")
        self.adaptive_space = subdivision_group.add_combo_box("Adaptive Space")
        self.frustum_ignore = subdivision_group.add_check_box("Frustum Ignore")
        self.uv_smoothing = subdivision_group.add_combo_box("Uv Smoothing")
        self.smooth_derivs = subdivision_group.add_check_box("Smooth Derivs")

        displacement_group = self.add_group("Displacement")
        self.padding = displacement_group.add_draggable_float("Padding")
        self.height = displacement_group.add_draggable_float("Height")
        self.zero_value = displacement_group.add_draggable_float("Zero Value")
        self.autobump = displacement_group.add_check_box("Autobump")
        self.autobump_visibility = displacement_group.add_draggable_float("Autobump Visibility",
                                               minimum=0, maximum=255, multiplier=1, decimals=0)

        normals_group = self.add_group("Normals")
        normals_group.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        self.smoothing = normals_group.add_check_box("Smoothing")

        self.type.addItems(("None", "Catmull-Clark", "Linear"))
        self.adaptive_metric.addItems(("Auto", "Edge Length", "Flatness"))
        self.adaptive_space.addItems(("Raster", "Object"))
        self.uv_smoothing.addItems(("Pin Corners", "Pin Borders", "Linear", "Smooth"))



