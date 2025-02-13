import os
import filecmp

import maya.cmds as cmds

import biomes.controller.maya.utils.biomes_utils
from ... model.biomes_model import BiomesModel
from ...files import bifrost as bifrost_files
from ... utils import file_utils, nomenclature

from .layers_controller import LayersController
from .assets_controller import AssetsController
from .scattering_controller import ScatteringController
from .transforms_controller import TransformsController
from .masks_controller import MasksController
from .surfaces_controller import SurfacesController

from .utils import biomes_utils, maya_utils


class MayaBiomesController(object):
    """
    Controller for maya, using bifrost 2.7.1 plugin or above
    Used by the view to access model data and doing actions in maya

    Most of the methods have their private siblings,
    where the non-protected will first update the model, then call it's protected sibling method,
    which will update the scene

    For example method "add_biome" is used by the view to add a biome,
    this method will do everything necessary to add a biome in model,
    then will call it's non-protected sibling method "_add_biome",
    which will add necessary content in the scene to add a biome

    Same thing for setters, "set_amount" will update the model with the given value,
    then call "_set_amount" method, which will set the value in maya

    For getters, "get_amount" gets the amount value from the model,
    while "_get_amount" method gets the amount value from the scene
    """

    def __init__(self, view=None):
        super().__init__()
        self.view = view
        self.model = BiomesModel()

        self.layers_controller = LayersController(self, self.model.layers)
        self.assets_controller = AssetsController(self, self.model.assets)
        self.scattering_controller = ScatteringController(self, self.model.scattering)
        self.transforms_controller = TransformsController(self, self.model.transforms)
        self.masks_controller = MasksController(self, self.model.masks)
        self.surfaces_controller = SurfacesController(self, self.model.surfaces)

        biomes_utils.load_plugins()
        self.bifrost_version = biomes_utils.get_bifrost_version_to_use()

        self.init_model_from_scene()

    @property
    def layers(self):
        return self.layers_controller

    @property
    def assets(self):
        return self.assets_controller

    @property
    def scattering(self):
        return self.scattering_controller

    @property
    def transforms(self):
        return self.transforms_controller

    @property
    def masks(self):
        return self.masks_controller

    @property
    def surfaces(self):
        return self.surfaces_controller

    def set_view(self, view):
        self.view = view

    def add_biome(self, biome_name):
        default_layer_name = nomenclature.DEFAULT_LAYER_NAME
        biome_data = self.model.get_default_biome_data()
        surfaces_shapes = maya_utils.get_selected_meshes()
        surfaces_transforms = [cmds.listRelatives(shape, p=True, f=True)[0] for shape in surfaces_shapes]
        for transform in surfaces_transforms:
            transform_name = maya_utils.get_object_name_from_path(transform)
            surface_data = self.surfaces_controller.model.get_default_biome_surface_data(transform_name)
            surface_data["type"] = "additive"
            surface_data["path"] = transform
            biome_data["surfaces"][transform_name] = surface_data

        biome_data = self.model.add_biome(biome_name, biome_data)
        self._add_biome(biome_name, biome_data)
        self.layers_controller.add_layer(biome_name, default_layer_name)

    def check_biome_name(self, biome_name):
        """
        Called by the view to check if the biome name is available
        Checks if a biome with this name already exist and if another node in maya clashes with this name
        biome_name:
        :Returns: error message if the biome name is not available, else return None
        :rtype:     or None
        """
        message = None
        if self.model.biome_exists(biome_name):
            message = "Biome '{}' already exists".format(biome_name)
        elif cmds.objExists("{}{}".format(self._get_biomes_location(), biome_name)):
            message = "An object '{}' already exists in Maya".format(biome_name)
        return message

    @staticmethod
    def assert_selection_for_biome_creation():
        """
        Makes sure selected objects are of type mesh and selection is not empty
        :Returns: error message if assertion failed, else None
        :rtype: str or None
        """
        if not maya_utils.get_selected_meshes():
            return "Select at least one mesh first"

    @staticmethod
    def pause_graphs_for_layer(biome_name, layer_name):
        biomes_utils.pause_graphs_for_layer(biome_name, layer_name)

    @staticmethod
    def unpause_graphs_for_layer(biome_name, layer_name):
        biomes_utils.unpause_graphs_for_layer(biome_name, layer_name)

    def rename_biome(self, biome_name, new_biome_name):
        """
        Renames the given biome
        Fix the name for maya if it contains invalid characters
        Also checks with the model if nothing is clashing, if so makes it unique
            biome_name: name of the biome to rename
            new_biome_name: new name for the biome
        :Returns: new biome name
        :rtype: str
        """
        self.model.rename_biome(biome_name, new_biome_name)
        self._rename_biome(biome_name, new_biome_name)

    def get_biomes_names(self):
        return self.model.get_biomes_names()

    def get_layers_names_for_biome(self, biome_name):
        return self.layers_controller.get_layers_names(biome_name)

    def init_model_from_scene(self):
        """
        Initializes model with scene data
        """
        self.model.reset_biomes_data()
        for biome_node in cmds.ls(type=nomenclature.BIOME_NODE_TYPE_NAME):
            biome_transform_path = cmds.listRelatives(biome_node, p=True, f=True)[0]
            biome_name = biome_transform_path.split("|")[-1]
            layers_transforms_path = biomes_utils.get_layers_transforms_paths_for_biome(biome_name)

            biome_data = self.model.get_default_biome_data()
            biome_data["surfaces"] = self.surfaces_controller._get_biome_surfaces_data(biome_name)
            for layer_transform_path in layers_transforms_path:
                layer_name = maya_utils.get_object_name_from_path(layer_transform_path)
                if biome_name in layer_name:
                    layer_name = layer_name[len(biome_name) + 1:]
                layer_data = self.layers_controller._get_layer_data(biome_name, layer_name)
                biome_data["layers"][layer_data["name"]] = layer_data
            self.model.add_biome(biome_name, biome_data)

    # --- PRIVATE ---

    def _add_biome(self, biome_name, biome_data):
        """
        Adds a biome in maya
        Args:
            biome_name: name of biome
        """
        biome_transform_dag_path = "{}{}".format(self._get_biomes_location(), biome_name)
        cmds.group(name=biome_name, em=True, w=True)
        cmds.createNode(
            nomenclature.BIOME_NODE_TYPE_NAME,
            name="{}_{}".format(biome_name, nomenclature.BIOME_NODE_TYPE_NAME),
            parent=biome_transform_dag_path
        )
        # Add surfaces groups
        cmds.group(name=nomenclature.SURFACES_GROUP_NAME, em=True, parent=biome_transform_dag_path)

        # Add surfaces maya nodes
        self.surfaces_controller.add_biome_surfaces_maya_nodes(biome_name, biome_data["surfaces"])

        # Add layers group
        cmds.group(name=nomenclature.LAYERS_GROUP_NAME, parent=biome_transform_dag_path, em=True)

    def _rename_biome(self, biome_name, new_biome_name):
        biome_transform_path = biomes_utils.get_biome_transform_path(biome_name)

        # Rename bifrost graphs of all layers
        for layer_name in self.layers_controller.get_layers_names(biome_name):
            # Rename scatter graph
            scatter_graph_transform_path = biomes_utils.get_scatter_graph_transform_path(
                biome_name, layer_name
            )
            new_scatter_graph_transform_name = biomes_utils.get_scatter_graph_transform_name(
                new_biome_name, layer_name
            )
            cmds.rename(scatter_graph_transform_path, new_scatter_graph_transform_name)

            # Rename instantiate graph
            instantiate_graph_transform_path = biomes_utils.get_instantiate_graph_transform_path(
                biome_name, layer_name
            )
            new_instantiate_graph_transform_name = biomes_utils.get_instantiate_graph_shape_name(
                new_biome_name, layer_name
            )
            cmds.rename(instantiate_graph_transform_path, new_instantiate_graph_transform_name)

        # Rename biome transform
        cmds.rename(biome_transform_path, new_biome_name)

    @staticmethod
    def _get_biomes_location():
        """
        Where all the biome nodes will be contained in maya
        :Returns: biome location dag path
        :rtype: str
        """
        return "|"

    def initialize_plugin(self):
        from .utils import bifrost_utils
        # Copy plugin and icons to maya plugins path
        app_dir_path = os.environ["MAYA_APP_DIR"]
        biomes_icon_name = "biomes.png"
        maya_version = maya_utils.get_maya_version()
        maya_version_path = "{}/{}".format(app_dir_path, maya_version)
        maya_plugins_path = "{}/plug-ins/".format(maya_version_path)
        maya_icons_path = "{}/prefs/icons".format(maya_version_path)
        biome_plugins_folder = file_utils.get_plugins_folder_path()
        maya_biomes_plugin_path = "{}/maya/biomes.py".format(biome_plugins_folder)
        biomes_icons_folder = file_utils.get_icons_folder_path()
        biomes_icon = "{}/{}".format(biomes_icons_folder, biomes_icon_name)
        if not os.path.exists(maya_plugins_path):
            os.mkdir(maya_plugins_path)
        file_utils.copy_file(maya_biomes_plugin_path, maya_plugins_path)
        file_utils.copy_file(biomes_icon, "{}/out_{}.png".format(maya_icons_path, nomenclature.BIOME_NODE_TYPE_NAME))

        # Get bifrost version
        bifrost_plugin = "bifrostGraph.py"
        maya_utils.load_plugin(bifrost_plugin)
        self.bifrost_version = biomes.controller.maya.utils.biomes_utils.get_supported_bifrost_version()
        # Copy biomes compounds and graphs to bifrost user compounds location
        user_path = file_utils.get_user_folder()
        bifrost_user_compound_path = "{}/Autodesk/Bifrost/Compounds/".format(user_path)
        biomes_compounds_folder = os.path.dirname(bifrost_files.__file__) + "/" + self.bifrost_version
        files_installed = []
        for file in os.scandir(biomes_compounds_folder):
            file_path, extension = os.path.splitext(file)
            file_name = os.path.basename(file_path)
            if not extension == ".json":
                continue
            source_path = biomes_compounds_folder + "\\" + file_name + extension
            target_path = bifrost_user_compound_path + file_name + extension
            if not os.path.exists(target_path) or not filecmp.cmp(target_path, source_path):
                file_utils.copy_file(file, bifrost_user_compound_path, file_name + extension)
                files_installed.append(file)

        if files_installed:
            if cmds.pluginInfo(bifrost_plugin, loaded=True, q=True):
                try:
                    cmds.unloadPlugin(bifrost_plugin, force=True)
                except RuntimeError:
                    return False

        maya_utils.load_plugin("biomes.py")

        return True
