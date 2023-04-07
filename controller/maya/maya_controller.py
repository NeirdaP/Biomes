import os
import shutil
import maya.cmds as cmds
import re
from collections import defaultdict
from ... model.biomes_model import BiomesModel
from . import maya_utils
from ...plugins.maya import biomes_node
from ...files import maya as maya_files
from ... utils import utils as global_utils


class MayaController(object):
    LAYERS_GROUP_SUFFIX = "_layers"

    def __init__(self, view):
        super().__init__()
        self.view = view
        self.model = BiomesModel()
        self._init_model_from_scene()

    def add_biome(self, biome_name):
        default_layer_name = self.model.DEFAULT_LAYER_NAME

        self.model.add_biome(biome_name)
        self._add_biome(biome_name)
        self.add_layer(biome_name, default_layer_name)

    def add_layer(self, biome_name, layer_name):
        layer_data = self.model.add_layer(biome_name, layer_name)
        self._add_layer(biome_name, layer_data)

        return layer_data

    def remove_layer(self, biome_name, biome_layer):
        self.model.remove_layer(biome_name, biome_layer)
        self._remove_layer(biome_name, biome_layer)

    def remove_current_layer(self):
        self.remove_layer(self.get_current_biome(), self.get_current_layer())

    def get_current_layer(self):
        return self.view.get_current_layer()

    def set_layer_visibility(self, biome_name, layer_name, visibility):
        self.model.set_layer_visibility(biome_name, layer_name, visibility)
        self._set_layer_visibility(biome_name, layer_name, visibility)

    def check_biome_name(self, biome_name):
        """
        Called by the view to check if the biome name is available
        Checks if a biome with this name already exist and if another node in maya clashes with this name
        :param biome_name:
        :return: error message if the biome name is not available, else return None
        :rtype: str or None
        """
        message = None
        if self.model.biome_exists(biome_name):
            message = "Biome '{}' already exists".format(biome_name)
        elif cmds.objExists("|{}".format(biome_name)):
            message = "An object '{}' already exists in Maya".format(biome_name)
        return message

    def assert_selection_for_biome_creation(self):
        """
        Make sure selected objects are of type mesh and selecion is not empty
        :return: error message if assertion faile, else None
        :rtype: str or None
        """
        if not self._get_selected_meshes():
            return "Please select a mesh first"

    def rename_biome(self, biome_name, new_biome_name):
        """
        Renames the given biome
        Fix the name for maya if it contains invalid characters
        Also checks with the model if nothing is clashing, if so makes it unique
        :param str biome_name: name of the biome to rename
        :param str new_biome_name: new name for the biome
        :return: new biome name
        :rtype: str
        """
        self.model.rename_biome(biome_name, new_biome_name)
        self._rename_biome(biome_name, new_biome_name)

    def rename_layer(self, biome_name, layer_name, new_layer_name):
        """
        Renames the given layer from the given biome
        Fix the name for maya if it contains invalid characters
        Also checks with the model if nothing is clashing, if so makes it unique
        :param str biome_name: name of biome
        :param str layer_name: name of the layer to rename
        :param str new_layer_name: new name for the layer
        :return: new layer name
        :rtype: str

        """
        new_layer_data = self.model.rename_layer(biome_name, layer_name, new_layer_name)
        new_layer_name = new_layer_data["name"]
        layer_path = self._get_layer_transform_path(biome_name, layer_name)
        cmds.rename(layer_path, new_layer_name)
        return new_layer_name

    @staticmethod
    def get_file_path(name):
        maya_files_folder_path = os.path.dirname(maya_files.__file__)
        return os.path.join(maya_files_folder_path, name)

    def get_biomes_names(self):
        return self.model.get_biomes_names()

    def get_default_layer_name(self):
        return self.model.DEFAULT_LAYER_NAME

    def get_current_biome(self):
        return self.view.get_current_biome()

    def get_layers_data(self, biome_name):
        return self.model.get_layers_data(biome_name)

    def update_view(self):
        return self.view.update_view()

    def set_current_biome(self, biome_name):
        self.view.set_current_biome(biome_name)

    def update_biomes_view(self):
        self.view.update_biomes_view()

    # --- PRIVATE ---

    def _add_biome(self, biome_name):
        """
        Adds a biome in maya
        :param biome_name: name of biome
        """
        selected_meshes = self._get_selected_meshes()
        biome_transform_dag_path = "{}{}".format(self._get_biomes_location(), biome_name)
        cmds.group(name=biome_name, em=True, w=True)
        biome_node = cmds.createNode(
            biomes_node.BiomesNode.TYPE_NAME,
            name="{}_{}".format(biome_name, biomes_node.BiomesNode.TYPE_NAME),
            parent=biome_transform_dag_path
        )
        for mesh in selected_meshes:
            message_attribute_name = self._get_next_available_message_name(biome_node)
            cmds.addAttr(
                biome_node,
                ln=message_attribute_name,
                at="message")
            cmds.connectAttr("{}.message".format(mesh), "{}.{}".format(biome_node, message_attribute_name))

        cmds.group(name=self._get_layers_group_name(biome_name), parent=biome_transform_dag_path, em=True)
        
    def _add_layer(self, biome_name, layer_data):
        """
        Add a layer in maya under the given biome
        :param biome_name: name of biome to add the layer to
        :param layer_name: name of layer
        """
        new_biome_path = self.get_file_path("new_layer.ma")
        maya_utils.import_file(new_biome_path)
        layer_name = layer_data["name"]
        cmds.rename("|{}".format(self.get_default_layer_name()), layer_name)
        cmds.parent("|{}".format(layer_name), self._get_layers_group_path(biome_name))
        layer_graph = self._get_layer_graph_path(biome_name, layer_name)
        meshes = self._get_meshes_from_biome(biome_name)
        for mesh in meshes:
            port_name = "object1"
            port_options = "pathinfo={path=" + mesh + ";setOperation=+;active=true}"
            cmds.vnnNode(
                layer_graph,
                "/meshes_inputs",
                createOutputPort=[port_name, "Amino::Object"],
                portOptions=port_options)

            cmds.vnnNode(
                layer_graph,
                "/ground_array",
                createInputPort=[port_name, "Amino::Object"]
            )
            cmds.vnnConnect(
                layer_graph,
                ".{}".format(port_name),
                "/ground_array.{}".format(port_name)
            )
        cmds.vnnCompound(layer_graph, "/", removeNode="to_delete")

    def _remove_layer(self, biome_name, layer_name):
        """
        Removes the given layer under the given biome in maya
        :param biome_name: name of biome the layer belongs to
        :param layer_name: name of the layer to remove
        :return:
        """
        layer_path = self._get_layer_transform_path(biome_name, layer_name)
        cmds.delete(layer_path)

    def _set_layer_visibility(self, biome_name, layer_name, visibility):
        graph_path = self._get_layer_graph_path(biome_name, layer_name)
        cmds.setAttr("{}.runOnDemand".format(graph_path), not visibility)

    def _get_meshes_from_biome(self, biome_name):
        biome_path = self._get_biome_node_path(biome_name)
        mesh_attributes = cmds.listAttr(biome_path, userDefined=True)
        meshes = []
        for attribute in mesh_attributes:
            value = cmds.listConnections("{}.{}".format(biome_name, attribute), s=True, )
            if value:
                meshes.append(value[0])

        return meshes

    def _get_layers_transforms_paths_for_biome(self, biome_path):
        """
        Gets all layer's bifrost nodes for the given biome node
        :param str biome_path: maya dag path of the biome to retrieve layers nodes
        :return: list of layers nodes
        :rtype: list
        """
        return [cmds.listRelatives(obj, p=True, f=True)[0]
                for obj in self._get_layers_graphs_paths_for_biome(biome_path)]

    def _get_layers_graphs_paths_for_biome(self, biome_path):
        return [obj for obj in cmds.listRelatives(biome_path, ad=True, f=True)
                if cmds.objectType(obj) == "bifrostGraphShape"]

    def _get_selected_meshes(self):
        """
        Gets the selected meshes
        If a transform is selected, and it's shape is of type mesh, takes the mesh shape instead
        :return: list of selected meshes
        :rtype: list[str]
        """
        selection = cmds.ls(sl=True, l=True)
        meshes = []
        for obj in selection:
            if cmds.objectType(obj) == "mesh":
                meshes.append(obj)
            elif cmds.objectType(obj) == "transform":
                shape = cmds.listRelatives(obj, s=True)
                if shape and cmds.objectType(shape[0]) == "mesh":
                    meshes.append(shape[0])
        return meshes

    def _get_biome_transform_path(self, biome_name):
        return cmds.listRelatives(self._get_biome_node_path(biome_name), p=True, f=True)[0]

    @staticmethod
    def _get_biome_node_path(biome_name):
        return cmds.ls(
            "{}_{}".format(
                biome_name,
                biomes_node.BiomesNode.TYPE_NAME),
            type=biomes_node.BiomesNode.TYPE_NAME,
            l=True)[0]

    def _get_layers_group_path(self, biome_name):
        """
        Gets the layers group path of the given biome
        The biome must exist in the scene
        :param str biome_name: name of biome
        :return: layers group dag path
        :rtype: str
        """
        return "|".join((self._get_biome_transform_path(biome_name), self._get_layers_group_name(biome_name)))

    def _get_layers_group_name(self, biome_name):
        return biome_name + self.LAYERS_GROUP_SUFFIX

    def _rename_biome(self, biome_name, new_biome_name):
        layers_group = self._get_layers_group_name(biome_name)
        new_layers_group = self._get_layers_group_name(new_biome_name)
        cmds.rename(layers_group, new_layers_group)
        cmds.rename(biome_name, new_biome_name)

    def _get_biomes_location(self):
        """
        Where all the biome nodes will be contained in maya
        :return: biome location dag path
        :rtype: str
        """
        return "|"

    def _get_layer_transform_path(self, biome_name, layer_name):
        return cmds.listRelatives(self._get_layer_graph_path(biome_name, layer_name), p=True, f=True)

    def _get_layer_graph_path(self, biome_name, layer_name):
        biome_path = self._get_biome_transform_path(biome_name)
        for graph in self._get_layers_graphs_paths_for_biome(biome_path):
            if graph.split("|")[-1].startswith(layer_name):
                return graph

    def _get_layer_visibility(self, layer):
        return not cmds.getAttr("{}.runOnDemand".format(layer))

    def _get_object_name_from_path(self, path):
        return path.split("|")[-1]

    def _init_model_from_scene(self):
        for biome_node in cmds.ls(type=biomes_node.BiomesNode.TYPE_NAME):
            biome_transform_path = cmds.listRelatives(biome_node, p=True, f=True)[0]
            biome_name = biome_transform_path.split("|")[-1]
            layers_paths = self._get_layers_transforms_paths_for_biome(biome_transform_path)
            biome_data = self.model.get_default_biome_data()
            for layer_path in layers_paths:
                layer_name = self._get_object_name_from_path(layer_path)
                layer_data = self.model.get_default_layer_data(layer_name)
                layer_data["visible"] = self._get_layer_visibility(layer_path)
                biome_data["layers"][layer_name] = layer_data
            self.model.add_biome(biome_name, biome_data)

    def _get_next_available_message_name(self, biome_node):
        """
        Gets the name of the next available message to create on a biome node
        :param str biome_node: biome node path
        :return: message name
        :rtype: str
        """
        message = "object_{}"
        message_attribute = cmds.listAttr(biome_node, userDefined=True) or []
        return message.format(str(len(message_attribute) + 1))


    @staticmethod
    def initialize_plugin():
        app_dir_path = os.environ["MAYA_APP_DIR"]
        biomes_icon_name = "biomes.png"
        maya_version = maya_utils.get_maya_version()
        maya_version_path = "{}/{}".format(app_dir_path, maya_version)
        maya_plugins_path = "{}/plug-ins".format(maya_version_path)
        maya_icons_path = "{}/prefs/icons".format(maya_version_path)
        biome_plugins_folder = global_utils.get_plugins_folder_path()
        maya_biomes_plugin_path = "{}/maya/biomes_node.py".format(biome_plugins_folder)
        biomes_icons_folder = global_utils.get_icons_folder_path()
        biomes_icon = "{}/{}".format(biomes_icons_folder, biomes_icon_name)
        shutil.copy(maya_biomes_plugin_path, maya_plugins_path)

        shutil.copy(biomes_icon, "{}/out_{}.png".format(maya_icons_path, biomes_node.BiomesNode.TYPE_NAME))

        maya_utils.load_plugin("biomes_node.py")

