import os
import maya.cmds as cmds

from .utils import biomes_utils, maya_utils
from biomes.files import maya as maya_files
from biomes.utils import nomenclature


class LayersController:

    def __init__(
            self,
            biomes_controller,
            model):
        """
        Args:
            biomes_controller (biomes.controller.maya.biomes_controller.MayaBiomesController): biomes controller
            model (biomes.model.layers_model.LayersModel): layers model
        """
        self.biomes_controller = biomes_controller
        self.model = model
        self.copied_layers = []  # List of copied layers data

    def add_layer(self, biome_name, layer_name, layer_data=None):
        layer_data = self.model.add_layer(biome_name, layer_name, layer_data)
        self._add_layer(biome_name, layer_data)

        return layer_data

    def get_copied_layers(self):
        return self.copied_layers

    def copy_layers(self, biome_name, layers_names):
        self.copied_layers = [self.get_layer_data(biome_name, layer_name).copy() for layer_name in layers_names]

    def paste_layers(self, biome_name):
        pasted_layers_data = []
        for layer_data in self.copied_layers:
            copied_layer_data = layer_data.copy()
            pasted_layer_data = self.add_layer(biome_name, copied_layer_data["name"], copied_layer_data)
            pasted_layers_data.append(pasted_layer_data)
        return pasted_layers_data

    def duplicate_layer(self, biome_name, layer_name):
        layer_data = self.model.duplicate_layer(biome_name, layer_name)
        self._add_layer(biome_name, layer_data)

        return layer_data

    def remove_layer(self, biome_name, layer_name):
        self.model.remove_layer(biome_name, layer_name)
        self._remove_layer(biome_name, layer_name)

    def set_layer_visibility(self, biome_name, layer_name, visibility):
        self.model.set_layer_visibility(biome_name, layer_name, visibility)
        self._set_layer_visibility(biome_name, layer_name, visibility)

    def rename_layer(self, biome_name, layer_name, new_layer_name):
        """
        Renames the given layer from the given biome
        Fix the name for maya if it contains invalid characters
        Also checks with the model if nothing is clashing, if so makes it unique
        Args:
            biome_name (str): name of biome
            layer_name (str): name of the layer to rename
            new_layer_name (str): new name for the layer
        Returns:
            (str): new layer name
        """
        new_layer_data = self.model.rename_layer(biome_name, layer_name, new_layer_name)
        self._rename_layer(biome_name, layer_name, new_layer_data["name"])
        return new_layer_data["name"]

    def get_new_layer_path(self):
        maya_files_folder_path = os.path.dirname(maya_files.__file__)
        return os.path.join(maya_files_folder_path, self.biomes_controller.bifrost_version, "new_layer.ma")

    @staticmethod
    def get_default_layer_name():
        return nomenclature.DEFAULT_LAYER_NAME

    def get_layers_data(self, biome_name):
        return self.model.get_layers_data(biome_name)

    def get_layers_names(self, biome_name):
        return self.get_layers_data(biome_name).keys()

    def get_layer_data(self, biome_name, layer_name):
        return self.model.get_layer_data(biome_name, layer_name)

    def _add_layer(self, biome_name, layer_data):
        """
        Add a layer in maya under the given biome
        Args:
            biome_name: name of biome to add the layer to
            layer_data: layer data
        """
        new_layer_path = self.get_new_layer_path()
        # Import the layer in a temp group to avoid clashing names in root scene
        temp_group = "biomes_layer_temp_group"
        temp_group_unique_path = maya_utils.make_object_path_unique("|" + temp_group)
        temp_group_unique_name = temp_group_unique_path.split("|")[-1]
        maya_utils.import_file(new_layer_path, temp_group_unique_name)
        layer_node = cmds.listRelatives(temp_group_unique_path, c=True, type="transform")[0]
        layer_name = layer_data["name"]

        layer_transform_name = layer_name

        cmds.rename("{}|{}".format(
            temp_group_unique_path, layer_node),
            layer_transform_name
        )
        cmds.parent("{}|{}".format(
            temp_group_unique_path, layer_transform_name),
            biomes_utils.get_layers_group_path(biome_name)
        )

        # Add assets group
        assets_group_path = biomes_utils.get_assets_group_path(biome_name, layer_name)
        asset_group_parent = "|".join(assets_group_path.split("|")[:-1])
        asset_group_name = nomenclature.ASSETS_GROUP_NAME
        cmds.group(name=asset_group_name, parent=asset_group_parent, em=True)

        # Add surfaces groups
        layer_transform_path = biomes_utils.get_layer_group_path(biome_name, layer_name)
        surfaces_group_name = nomenclature.SURFACES_GROUP_NAME
        cmds.group(name=surfaces_group_name, parent=layer_transform_path, em=True)

        # Add textures group
        cmds.group(name=nomenclature.TEXTURES_GROUP_NAME, em=True, parent=layer_transform_path)

        # Add and set surfaces maya nodes
        self.biomes_controller.surfaces_controller.add_layer_surfaces_maya_nodes(
            biome_name, layer_name, layer_data["surfaces"]
        )

        # Rename scatter and instantiate graphs
        # They need to have biome name and layer name as suffix to avoid having identical bifrost graph shape names.
        # Identical bifrost graph shapes names causes graphs to be linked and un-editable.
        cmds.rename(
            "scatter_graph",
            biomes_utils.get_scatter_graph_transform_name(biome_name, layer_name)
        )
        cmds.rename(
            "instantiate_graph",
            biomes_utils.get_instantiate_graph_transform_name(biome_name, layer_name)
        )

        # Delete temp group
        cmds.delete(temp_group_unique_path)

        # Set layer data
        self._set_layer_data(biome_name, layer_data.copy())

        biomes_utils.unpause_graphs_for_layer(biome_name, layer_name)

    def _set_layer_data(self, biome_name, layer_data):
        layer_name = layer_data["name"]
        biome_data = self.biomes_controller.model.get_biome_data(biome_name)
        self.biomes_controller.surfaces_controller.set_layer_biome_surfaces_data(
            biome_name, layer_name, biome_data["surfaces"]
        )
        self.biomes_controller.surfaces_controller.set_layer_surfaces_data(
            biome_name, layer_name, layer_data["surfaces"]
        )
        self.biomes_controller.assets_controller.set_layer_assets_data(
            biome_name, layer_name, layer_data["assets"].copy()
        )
        self.biomes_controller.scattering_controller.set_layer_scattering_data(
            biome_name, layer_name, layer_data["scattering"]
        )
        self.biomes_controller.transforms_controller.set_layer_transforms_data(
            biome_name, layer_name, layer_data["transforms"]
        )
        self.biomes_controller.masks_controller.set_layer_mask_data(
            biome_name, layer_name, layer_data["mask"]
        )

    @staticmethod
    def _rename_layer(biome_name, layer_name, new_layer_name):

        # Rename bifrost graphs
        # Rename Scatter graph
        scatter_graph_transform_path = biomes_utils.get_scatter_graph_transform_path(biome_name, layer_name)
        new_scatter_graph_transform_name = biomes_utils.get_scatter_graph_transform_name(biome_name, new_layer_name)
        cmds.rename(scatter_graph_transform_path, new_scatter_graph_transform_name)

        # Rename Instantiate graph
        instantiate_graph_transform_path = biomes_utils.get_instantiate_graph_transform_path(biome_name, layer_name)
        new_instantiate_transform_name = biomes_utils.get_instantiate_graph_transform_name(biome_name, new_layer_name)
        cmds.rename(instantiate_graph_transform_path, new_instantiate_transform_name)

        # Rename layer transform
        layer_path = biomes_utils.get_layer_group_path(biome_name, layer_name)
        cmds.rename(layer_path, new_layer_name)
        return new_layer_name

    @staticmethod
    def _remove_layer(biome_name, layer_name):
        """
        Removes the given layer under the given biome in maya
        Args:
            biome_name: name of biome the layer belongs to
            layer_name: name of the layer to remove
        """
        layer_path = biomes_utils.get_layer_group_path(biome_name, layer_name)
        cmds.delete(layer_path)

    @staticmethod
    def _set_layer_visibility(biome_name, layer_name, visibility):
        if visibility:
            biomes_utils.unpause_graphs_for_layer(biome_name, layer_name)
        else:
            biomes_utils.pause_graphs_for_layer(biome_name, layer_name)

    @staticmethod
    def _get_layer_transform_name(biome_name, layer_name):
        return "{}_{}".format(biome_name, layer_name)

    @staticmethod
    def _get_layer_visibility(biome_name, layer_name):
        layer_graphs_paths = biomes_utils.get_layers_graphs_paths_for_layer(biome_name, layer_name)
        return all(
            [not cmds.getAttr("{}.runOnDemand".format(layer_graph_path)) for layer_graph_path in layer_graphs_paths]
        )

    def _get_layer_data(self, biome_name, layer_name):
        layer_data = self.model.get_default_layer_data(layer_name)
        layer_data["assets"] = self.biomes_controller.assets_controller.get_assets_data_from_scene(
            biome_name, layer_name
        )
        layer_data["visible"] = self._get_layer_visibility(biome_name, layer_name)
        layer_data["scattering"] = self.biomes_controller.scattering_controller.get_layer_scattering_data_from_scene(
            biome_name, layer_name)
        layer_data["transforms"] = self.biomes_controller.transforms_controller.get_layer_transforms_data_from_scene(
            biome_name, layer_name)
        layer_data["mask"] = self.biomes_controller.masks_controller.get_layer_mask_data_from_scene(
            biome_name, layer_name)
        layer_data["surfaces"] = self.biomes_controller.surfaces_controller.get_layer_surfaces_data_from_scene(
            biome_name, layer_name)

        return layer_data
