import os
import shutil
import maya.cmds as cmds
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
        self.init_model_from_scene()

    def add_biome(self, name):
        default_layer_name = self.model.DEFAULT_LAYER_NAME
        cmds.createNode(biomes_node.BiomesNode.TYPE_NAME, name="{}Shape".format(name), parent=name)
        cmds.group(name=self.get_layers_group(name), parent=name, em=True)
        self.model.add_biome(name)
        self.add_layer(name, default_layer_name)

    def add_layer(self, biome_name, layer_name):
        layer_name = self.model.add_layer(biome_name, layer_name)
        new_biome_path = self.get_file_path("new_layer.ma")
        maya_utils.import_file(new_biome_path)
        cmds.rename("|{}".format(self.get_default_layer_name()), layer_name)
        cmds.parent("|{}".format(layer_name), self.get_layers_group(biome_name))

        return layer_name

    def rename_layer(self, biome_name, layer_name, new_layer_name):
        new_layer_name = self.model.rename_layer(biome_name, layer_name, new_layer_name)
        layer_path = self.get_layer_dag_path(biome_name, layer_name)
        cmds.rename(layer_path, new_layer_name)

    @staticmethod
    def get_file_path(name):
        maya_files_folder_path = os.path.dirname(maya_files.__file__)
        return os.path.join(maya_files_folder_path, name)

    def init_model_from_scene(self):
        for biome_node in cmds.ls(type="biomesNode"):
            biome_transform_path = cmds.listRelatives(biome_node, p=True, f=True)[0]
            biome_name = biome_transform_path.split("|")[-1]
            layers = self.get_layers_nodes_for_biome(biome_transform_path)
            if not layers:
                continue
            layers_data = dict()
            for layer in layers:
                layers_data[layer] = {"visible": True}
            self.model.add_biome(biome_name, layers_data)

    @staticmethod
    def get_layers_nodes_for_biome(biome_path):
        """
        Gets all layer's bifrost nodes for the given biome node
        :param str biome_path: maya dag path of the biome to retrieve layers nodes
        :return: list of layers nodes
        :rtype: list
        """
        return [cmds.listRelatives(node, p=True)[0] for node in
                cmds.listRelatives(biome_path, ad=True, f=True) if cmds.objectType(node) == "bifrostGraphShape"]

    def get_biomes_names(self):
        return self.model.get_biomes_names()

    def get_default_layer_name(self):
        return self.model.DEFAULT_LAYER_NAME

    def get_current_biome(self):
        return self.view.get_current_biome()

    def get_layers_data(self, biome_name):
        return self.model.get_layers_data(biome_name)

    def refresh_view(self):
        return self.view.refresh()

    def get_layer_dag_path(self, biome_name, layer_name):
        return "|".join((biome_name, self.get_layers_group(biome_name), layer_name))

    def get_layers_group(self, biome_name):
        return biome_name + self.LAYERS_GROUP_SUFFIX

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

