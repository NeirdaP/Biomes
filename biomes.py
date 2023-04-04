
from qtpy import QtWidgets, QtCore
from .utils import utils
from . import biomes_css
from . ui.maya import dock
from . controller.maya.maya_controller import MayaController


class MainWindow(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Biomes")
        self.setLayout(QtWidgets.QVBoxLayout())
        biomes_icon = utils.get_icon("biomes.png")
        self.setWindowIcon(biomes_icon)
        data = [{"name": "Forest", "layers": [{"name": "Trees", "visible": True}, {"name": "Bushes", "visible": True}]},
                 {"name": "Desert", "layers": [{"name": "Cactus", "visible": True}, {"name": "Rocks", "visible": True}]}
        ]

        self.controller = MayaController(self)
        self.biome_section = BiomesSection(self.controller, self)

        self.layers_table = BiomeLayers(self.controller, self)

        self.layout().addWidget(self.biome_section)
        self.layout().addWidget(self.layers_table)
        self.layout().addWidget(LayerButtons(self.controller, self.layers_table))

        self.setStyleSheet(biomes_css.BIOMES_CSS)
        self.refresh()

    def get_current_biome(self):
        return self.biome_section.biomes_combo_box.get_current_biome()

    def set_current_biome(self, name):
        self.biome_section.biomes_combo_box.set_current_biome(name)

    def refresh_layers_view(self):
        self.layers_table.refresh()

    def refresh_biomes_view(self):
        self.biome_section.biomes_combo_box.refresh()

    def refresh(self):
        self.biome_section.biomes_combo_box.refresh()
        self.layers_table.refresh()


class BiomeButton(QtWidgets.QPushButton):
    def __init__(self, parent=None):
        super().__init__(parent)


class LayerButtons(QtWidgets.QWidget):
    def __init__(self, controller, layers_table, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.setLayout(QtWidgets.QHBoxLayout())
        spacer = QtWidgets.QSpacerItem(50, 0, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.layout().addItem(spacer)
        self.layout().addWidget(RemoveLayerButton(layers_table))
        self.layout().addWidget(AddLayerButton(controller, layers_table))


class AddLayerButton(BiomeButton):
    def __init__(self, controller, layers_table, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.layers_table = layers_table
        self.setIcon(utils.get_icon("add_layer.png"))
        self.setToolTip("Add layer")
        self.clicked.connect(self._add_layer)

    def _add_layer(self):
        self.layers_table.add_layer(self.controller.get_default_layer_name())


class RemoveLayerButton(BiomeButton):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setIcon(utils.get_icon("remove_layer.png"))
        self.setToolTip("Remove layer")


class LayerNameItem(QtWidgets.QTableWidgetItem):

    def __init__(self, controller, name):
        super().__init__(name)
        self.controller = controller
        self.name = name
        self.setTextAlignment(QtCore.Qt.AlignCenter)

    def layer_name_changed(self):
        if not self.name == self.text():
            self.controller.rename_layer(self.controller.get_current_biome(), self.name, self.text())
            self.name = self.text()


class BiomeLayers(QtWidgets.QTableWidget):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window
        self.setShowGrid(False)
        self.horizontalHeader().setStretchLastSection(True)
        self.horizontalHeader().hide()
        self.verticalHeader().hide()
        self.setColumnCount(2)
        self.setColumnWidth(0, 20)
        self.itemChanged.connect(self.item_changed)

    def add_layer(self, name):
        layer_name = self.controller.add_layer(self.main_window.get_current_biome(), name)
        self.add_view_layer(layer_name)

    def add_view_layer(self, name):
        row = self.rowCount()
        vis_button = LayerVisibilityButton(self)
        self.insertRow(row)
        self.setCellWidget(row, 0, vis_button)
        item = LayerNameItem(self.controller, name)
        self.setItem(row, 1, item)

    def set_view_data(self, layers_data):
        for i, (name, layer_data) in enumerate(layers_data.items()):
            self.add_view_layer(name)

    def item_changed(self, item):
        item.layer_name_changed()

    def refresh(self):
        self.setRowCount(0)
        self.set_view_data(self.controller.get_layers_data(self.controller.get_current_biome()))


class LayerVisibilityButton(QtWidgets.QCheckBox):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.visible_icon_path = utils.get_icon_path("visible.png")
        self.hidden_icon_path = utils.get_icon_path("hidden.png")

        self.toggled.connect(self.toggle_visibility)

    def toggle_visibility(self):
        pass


class BiomesSection(QtWidgets.QWidget):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.setLayout(QtWidgets.QHBoxLayout())
        self.biomes_combo_box = BiomesComboBox(controller, main_window)
        self.add_biome_button = AddBiomeButton(controller, main_window)
        self.layout().addWidget(self.biomes_combo_box)
        self.layout().addWidget(self.add_biome_button)


class AddBiomeDialog(QtWidgets.QInputDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Biome")
        self.setLabelText("Biome name")


class AddBiomeButton(QtWidgets.QPushButton):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window

        self.setToolTip("Add biome")
        self.setSizePolicy(QtWidgets.QSizePolicy.Maximum, QtWidgets.QSizePolicy.Maximum)
        self.clicked.connect(self.show_add_biome_dialogue)

    def show_add_biome_dialogue(self):
        biome_name, ok = AddBiomeDialog.getText(self, "Add biome",
                                        "Biome name:", QtWidgets.QLineEdit.Normal)
        if biome_name and ok:
            self.controller.add_biome(biome_name)
            self.main_window.refresh_biomes_view()
            self.main_window.set_current_biome(biome_name)


class BiomesComboBox(QtWidgets.QComboBox):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window
        self.setToolTip("Current Biome")
        self.currentTextChanged.connect(self.update_layers_view)

    def refresh(self):
        self.clear()
        biomes = self.controller.get_biomes_names()
        for biome in biomes:
            self.addItem(biome)

    def update_layers_view(self):
        self.main_window.refresh_layers_view()

    def set_current_biome(self, biome_name):
        self.setCurrentText(biome_name)

    def get_current_biome(self):
        return self.currentText()


def show_maya_biomes():
    MayaController.initialize_plugin()
    biomes_window = MainWindow()
    maya_dock = dock.MayaDock(biomes_window)

    maya_dock.show_dock()

