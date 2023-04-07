import re
from qtpy import QtWidgets, QtCore, QtGui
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
        self.layers_buttons = LayerButtons(self.controller, self)
        self.layer_settings = LayerSettings(self.controller, self)
        self.layout().addWidget(self.biome_section)
        self.layout().addWidget(self.layers_table)
        self.layout().addWidget(self.layers_buttons)
        self.layout().addWidget(self.layer_settings)

        self.setStyleSheet(biomes_css.BIOMES_CSS)
        self.update_view()

        self.initializing = False

    def get_current_biome(self):
        return self.biome_section.biomes_combo_box.get_current_biome()

    def get_current_layer(self):
        return self.layers_table.get_current_layer()

    def add_layer(self, layer_name):
        self.layers_table.add_layer(layer_name)

    def set_current_biome(self, name):
        self.biome_section.biomes_combo_box.set_current_biome(name)

    def set_layers_buttons_enabled(self, enabled):
        self.layers_buttons.remove_layer_button.setEnabled(enabled)
        self.layers_buttons.add_layer_button.setEnabled(enabled)

    def set_remove_layer_button_enabled(self, enabled):
        self.layers_buttons.remove_layer_button.setEnabled(enabled)

    def set_add_layer_button_enabled(self, enabled):
        self.layers_buttons.add_layer_button.setEnabled(enabled)

    def set_edit_biome_name_button_enabled(self, enabled):
        self.biome_section.edit_biome_name_button.setEnabled(enabled)

    def update_enabled_buttons(self):
        if self.get_current_biome():
            self.set_edit_biome_name_button_enabled(True)
            self.set_add_layer_button_enabled(True)
        else:
            self.set_edit_biome_name_button_enabled(False)
            self.set_add_layer_button_enabled(False)
        if self.get_current_layer():
            self.set_remove_layer_button_enabled(True)
        else:
            self.set_add_layer_button_enabled(False)

    def update_layers_view(self):
        self.layers_table.update_view()

    def update_biomes_view(self):
        self.biome_section.biomes_combo_box.update_view()

    def update_layer_selection(self):
        self.layers_table.update_layer_selection()

    def update_view(self):
        self.update_biomes_view()
        self.update_enabled_buttons()
        self.update_layer_selection()


class BaseButton(QtWidgets.QPushButton):
    def __init__(self, parent=None):
        super().__init__(parent)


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
            label="Remove <font color=yellow>{}</font>?".format(self.controller.get_current_layer()),
            parent=self).show()


class NameValidator(QtGui.QValidator):
    """
    Validator to restrict user inputs
    Restrictions:
    - alphabetical characters
    - integers
    - underscores
    - Accepts spaces,but replace them by underscores when input is validated
    - The first character can't be an integer
    """
    def __init__(self):
        super().__init__()
        self.pattern = r"^(?=\s*$)|([a-zA-Z_])[a-zA-Z0-9_]*$"
        self.pattern_with_spaces = r"^[a-zA-Z_][a-zA-Z0-9_\s]*$"

    def validate(self, string, pos):
        if re.match(self.pattern, string):
            return QtGui.QValidator.Acceptable
        elif re.match(self.pattern_with_spaces, string):
            return QtGui.QValidator.Intermediate
        else:
            return QtGui.QValidator.Invalid

    def fixup(self, string):
        """
        This method is a Qt method
        It's supposed to return the fixed string, but this Pyside implementation
        of this method is bad and the result gets lost, so we set the text of the line edit directly
        :param str string: line edit content
        """
        return string.replace(" ", "_")


class LayerNameLineEdit(QtWidgets.QLineEdit):
    """
    Called when editing a LayerNameItem in the BiomesLayers
    Implemented to match alignment of LayerNameItem and setting a custom validator (see NameValidator)
    """
    def __init__(self, parent):
        super().__init__(parent)
        self.setAlignment(QtCore.Qt.AlignCenter)
        validator = NameValidator()
        self.setValidator(validator)


class LayerNameDelegate(QtWidgets.QItemDelegate):
    """
    Delegate for layer name edition
    Calling LayerNameLineEdit
    """
    def createEditor(self, parent, option, index):
        return LayerNameLineEdit(parent)


class LayerNameItem(QtWidgets.QTableWidgetItem):
    """
    Item contained by BiomeLayers representing the name of the layer
    """
    def __init__(self, controller, name):
        super().__init__(name)
        self.controller = controller
        self.name = name
        self.setTextAlignment(QtCore.Qt.AlignCenter)

    def layer_name_changed(self):
        if not self.name == self.text():
            layer_name = self.controller.rename_layer(self.controller.get_current_biome(), self.name, self.text())
            self.name = layer_name
            self.setText(layer_name)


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
        self.setItemDelegateForColumn(1, LayerNameDelegate())
        self.setColumnWidth(0, 20)
        self.setFocusPolicy(QtCore.Qt.NoFocus)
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
        self._add_layer(layer_data)
        return layer_data

    def remove_current_layer(self):
        """
        Function called when user adds a layer when pressing RemoveLayerButton
        Removes the current layer
        :return:
        """
        self.controller.remove_layer(self.main_window.get_current_biome(), self.get_current_layer())
        self._remove_current_layer()

    def _remove_current_layer(self):
        """
        Remove the current layer from the layers table
        Only affects view
        """
        self.removeRow(self.currentRow())

    def _add_layer(self, layer_data):
        """
        Adds a layer in the layers table and make it current layer
        Only affects view
        :param name: name of the layer
        """
        row = self.rowCount()
        layer_name = layer_data["name"]
        vis_button = LayerVisibilityButton(self.controller, self.main_window, self)
        self.insertRow(row)
        self.setCellWidget(row, 0, vis_button)
        layer_name = LayerNameItem(self.controller, layer_name)
        self.setItem(row, 1, layer_name)
        self.setCurrentItem(self.item(row, 1))
        print(layer_data["visible"])
        vis_button.setChecked(layer_data["visible"])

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
        self.set_data(self.controller.get_layers_data(self.controller.get_current_biome()))
        self.update_layer_selection()

    def update_layer_selection(self):
        if not self.get_current_layer():
            self.setCurrentItem(self.item(0, 1))

    def _item_changed(self, item):
        item.layer_name_changed()

    def _item_selection_changed(self):
        if self.get_current_layer():
            self.main_window.set_remove_layer_button_enabled(True)
        else:
            self.main_window.set_remove_layer_button_enabled(False)


class LayerVisibilityButton(QtWidgets.QCheckBox):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window
        self.layers_table = parent
        self.visible_icon_path = utils.get_icon_path("visible.png")
        self.hidden_icon_path = utils.get_icon_path("hidden.png")

        self.toggled.connect(self.toggle_visibility)

    def toggle_visibility(self):
        layer_name = self.layers_table.get_layer_name_from_vis_button(self)
        self.controller.set_layer_visibility(self.main_window.get_current_biome(), layer_name, self.isChecked())


class BiomesSection(QtWidgets.QWidget):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.setLayout(QtWidgets.QHBoxLayout())
        self.biomes_combo_box = BiomesComboBox(controller, main_window)
        self.edit_biome_name_button = EditBiomeNameButton(controller, main_window)
        self.add_biome_button = AddBiomeButton(controller, main_window)
        self.layout().addWidget(self.biomes_combo_box)
        self.layout().addWidget(self.edit_biome_name_button)
        self.layout().addWidget(self.add_biome_button)


class BaseConfirmDialog(QtWidgets.QMessageBox):

    def __init__(self,
                 controller,
                 main_window,
                 title="Confirm",
                 label="Are you sure?",
                 parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window
        self.setWindowTitle(title)
        self.setText(label)
        if parent:
            self.setWindowIcon(parent.icon())
        self.addButton(QtWidgets.QMessageBox.No).clicked.connect(self._on_cancel_pressed)
        self.addButton(QtWidgets.QMessageBox.Yes).clicked.connect(self._on_ok_pressed)

    def _on_ok_pressed(self):
        raise NotImplementedError

    def _on_cancel_pressed(self):
        self.close()


class RemoveLayerConfirmDialog(BaseConfirmDialog):

    def _on_ok_pressed(self):
        self.controller.remove_layer(self.controller.get_current_biome(), self.controller.get_current_layer())
        self.main_window.update_layers_view()


class BaseInputDialog(QtWidgets.QDialog):
    """
    Base Input Dialog for Biomes inputs
    Implement on_ok_pressed (mandatory) and on_cancel_pressed method (optional)
    """
    def __init__(self, controller,
                 main_window,
                 title="Dialog",
                 label="Name",
                 default_text="",
                 select_text=False,
                 parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window
        if parent:
            self.setWindowIcon(parent.icon())
        self.setWindowTitle(title)
        self.setLayout(QtWidgets.QVBoxLayout())
        self.layout().setSizeConstraint(QtWidgets.QLayout.SetFixedSize)
        self.error_message = QtWidgets.QLabel("")

        self.input_layout = QtWidgets.QHBoxLayout()
        self.buttons_layout = QtWidgets.QHBoxLayout()
        self.layout().addLayout(self.input_layout)
        self.layout().addLayout(self.buttons_layout)

        self.label = QtWidgets.QLabel(label)
        self.edit_line = QtWidgets.QLineEdit(default_text)
        if select_text:
            self.edit_line.selectAll()
        self.edit_line.setValidator(NameValidator())
        self.button_box = QtWidgets.QDialogButtonBox(QtWidgets.QDialogButtonBox.Ok | QtWidgets.QDialogButtonBox.Cancel)
        self.button_box.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        self.input_layout.addWidget(self.label)
        self.input_layout.addWidget(self.edit_line)
        self.buttons_layout.addWidget(self.button_box)

        self.button_box.accepted.connect(self._on_ok_pressed)
        self.button_box.rejected.connect(self._on_cancel_pressed)

    def _on_ok_pressed(self):
        """
        Triggered when ok button is pressed
        """
        raise NotImplementedError

    def _on_cancel_pressed(self):
        """
        Triggered when cancel button is pressed
        """
        self.close()

    def display_error_message(self, error_message):
        """
        Call this in _on_ok_pressed when input is not valid to display an error message
        :param str error_message: error message
        """
        self.layout().insertWidget(0, self.error_message)
        self.error_message.setText("<font color=orange> {} </font>".format(error_message))


class EditBiomeNameDialog(BaseInputDialog):

    def _on_ok_pressed(self):
        new_biome_name = self.edit_line.text()
        if new_biome_name:
            error_message = self.controller.check_biome_name(new_biome_name)
            if not error_message:
                self.controller.rename_biome(self.controller.get_current_biome(), self.edit_line.text())
                self.controller.update_biomes_view()
                self.close()
            else:
                self.display_error_message(error_message)


class EditBiomeNameButton(BaseButton):

    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window
        self.setToolTip("Rename biome")
        self.setSizePolicy(QtWidgets.QSizePolicy.Maximum, QtWidgets.QSizePolicy.Maximum)
        self.setIcon(utils.get_icon("pencil.png"))
        self.clicked.connect(self.show_edit_biome_name_dialog)

    def show_edit_biome_name_dialog(self):
        EditBiomeNameDialog(self.controller,
                            self.main_window,
                            title="Edit Biome Name",
                            label="Biome name",
                            default_text=self.controller.get_current_biome(),
                            select_text=True,
                            parent=self).show()


class AddBiomeDialog(BaseInputDialog):

    def _on_ok_pressed(self):
        biome_name = self.edit_line.text()

        if not biome_name:
            self.display_error_message("Enter a name")
            return

        selection_error_message = self.controller.assert_selection_for_biome_creation()
        if selection_error_message:
            self.display_error_message(selection_error_message)
            return

        name_error_message = self.controller.check_biome_name(biome_name)
        if name_error_message:
            self.display_error_message(name_error_message)
            return

        self.controller.add_biome(biome_name)
        self.controller.update_biomes_view()
        self.controller.set_current_biome(biome_name)
        self.close()


class AddBiomeButton(BaseButton):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window

        self.setToolTip("Add biome")
        self.setSizePolicy(QtWidgets.QSizePolicy.Maximum, QtWidgets.QSizePolicy.Maximum)
        self.setIcon(utils.get_icon("plus.png"))
        self.clicked.connect(self.show_add_biome_dialogue)

    def show_add_biome_dialogue(self):
        AddBiomeDialog(self.controller,
                       self.main_window,
                       title="Add Biome",
                       label="Biome name",
                       parent=self).show()


class BiomesComboBox(QtWidgets.QComboBox):
    def __init__(self, controller, main_window, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.main_window = main_window
        self.setToolTip("Current Biome")
        self.currentTextChanged.connect(self._on_biome_selection_changed)

    def update_view(self):
        self.clear()
        biomes = self.controller.get_biomes_names()
        for biome in biomes:
            self.addItem(biome)

    def set_current_biome(self, biome_name):
        self.setCurrentText(biome_name)

    def get_current_biome(self):
        return self.currentText()

    def _on_biome_selection_changed(self):
        self.main_window.update_layers_view()
        self.main_window.set_add_layer_button_enabled(True)
        self.main_window.set_edit_biome_name_button_enabled(True)


def show_maya_biomes():
    MayaController.initialize_plugin()
    biomes_window = MainWindow()
    maya_dock = dock.MayaDock(biomes_window)

    maya_dock.show_dock()

