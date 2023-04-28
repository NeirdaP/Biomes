from qtpy import QtWidgets, QtCore

from biomes.ui.biomes_widgets import BaseButton, NameItem, NameDelegate, BaseConfirmDialog, VisibilityCheckBox, TableWidget
from biomes.utils import utils


class LayerButtons(QtWidgets.QWidget):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.setLayout(QtWidgets.QHBoxLayout())
        spacer = QtWidgets.QSpacerItem(50, 0, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.layout().addItem(spacer)
        self.remove_layer_button = RemoveLayerButton(controller, main_window)
        self.add_layer_button = AddLayerButton(controller, main_window)
        self.layout().addWidget(self.remove_layer_button)
        self.layout().addWidget(self.add_layer_button)


class AddLayerButton(BaseButton):

    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window
        self.setIcon(utils.get_icon("add_layer.png"))
        self.setToolTip("Add layer")
        self.clicked.connect(self._add_layer)

    def _add_layer(self):
        self.main_window.add_layer(self.controller.get_default_layer_name())


class RemoveLayerButton(BaseButton):

    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window
        self.setIcon(utils.get_icon("remove_layer.png"))
        self.setToolTip("Remove layer")
        self.setEnabled(False)
        self.clicked.connect(self._show_remove_layer_dialog)

    def _show_remove_layer_dialog(self):
        RemoveLayerConfirmDialog(
            self.controller,
            self.main_window,
            title="Remove Layer",
            label="Remove <font color=yellow>{}</font>?".format(self.main_window.get_current_layer()),
            parent=self).show()


class LayerNameItem(NameItem):
    """
    Item contained by BiomeLayers representing the name of the layer
    """

    def name_changed(self):
        if not self.name == self.text():
            layer_name = self.controller.rename_layer(self.main_window.get_current_biome(), self.name, self.text())
            self.name = layer_name
            self.setText(layer_name)


class LayerVisibilityCheckBox(VisibilityCheckBox):

    def toggle_visibility(self):
        layer_name = self.layers_table.get_layer_name_from_vis_button(self)
        self.controller.set_layer_visibility(self.main_window.get_current_biome(), layer_name, self.isChecked())


class RemoveLayerConfirmDialog(BaseConfirmDialog):

    def _on_ok_pressed(self):
        self.controller.remove_layer(self.main_window.get_current_biome(), self.main_window.get_current_layer())
        self.main_window.update_layers_view()


class BiomeLayers(QtWidgets.QWidget):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window
        self.setLayout(QtWidgets.QVBoxLayout())
        self.layers_table = LayersTable(controller, main_window)
        self.layers_buttons = LayerButtons(controller, main_window)
        self.layout().addWidget(self.layers_table)
        self.layout().addWidget(self.layers_buttons)

    def get_current_layer(self):
        return self.layers_table.get_current_layer()


class LayersTable(TableWidget):

    def __init__(self, controller, main_window, parent=None):
        super().__init__(controller, main_window, 2, parent)
        self.setColumnWidth(0, 20)
        self.setItemDelegateForColumn(1, NameDelegate())
        self.horizontalHeader().hide()
        self.horizontalHeader().setStretchLastSection(True)
        self.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectItems)
        self.setSelectionMode(QtWidgets.QAbstractItemView.SingleSelection)
        self.itemChanged.connect(self._item_changed)
        self.itemSelectionChanged.connect(self._item_selection_changed)

    def get_current_layer(self):
        if self.currentItem():
            return self.currentItem().text()

    def add_layer(self, name):
        """
        Function called when AddLayerButton is pressed by user
        Adds a layer with the given name
        :param str name: name of the layer
        """
        layer_data = self.controller.add_layer(self.main_window.get_current_biome(), name)
        row = self._add_layer(layer_data)
        self.setCurrentItem(self.item(row, 1))

    def _add_layer(self, layer_data):
        """
        Adds a layer in the layers table and make it current layer
        Only affects view
        :param name: name of the layer
        :return: row index of added layer
        :rtype: int
        """
        row = self.rowCount()
        layer_name = layer_data["name"]
        vis_button = LayerVisibilityCheckBox(self.controller, self.main_window, self)
        self.insertRow(row)
        vis_item = QtWidgets.QTableWidgetItem()
        vis_item.setFlags(QtCore.Qt.NoItemFlags)
        self.setItem(row, 0, vis_item)
        self.setCellWidget(row, 0, vis_button)

        layer_name = LayerNameItem(self.controller, self.main_window, layer_name)
        self.setItem(row, 1, layer_name)
        vis_button.setChecked(layer_data["visible"])
        return row

    def get_layer_name_from_vis_button(self, widget):
        for row in range(self.rowCount()):
            if self.cellWidget(row, 0) is widget:
                return self.item(row, 1).text()

    def set_data(self, layers_data):
        for i, (name, layer_data) in enumerate(layers_data.items()):
            self._add_layer(layer_data)

    def update_view(self):
        """
        Updates layers table view with the current biome data
        """
        self.setRowCount(0)
        self.set_data(self.controller.get_layers_data(self.main_window.get_current_biome()))
        self.update_layer_selection()

    def update_layer_selection(self):
        if not self.get_current_layer():
            self.setCurrentItem(self.item(0, 1))

    def _item_changed(self, item):
        if isinstance(item, NameItem):
            item.name_changed()

    def _item_selection_changed(self):
        if self.get_current_layer():
            self.main_window.set_remove_layer_button_enabled(True)
        else:
            self.main_window.set_remove_layer_button_enabled(False)
        self.main_window.update_layer_settings()
