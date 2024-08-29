from typing import List
from . import model_utils


class AssetsModel:

    def __init__(self, biomes_model):
        """
        Args:
            biomes_model: Biomes model
        """
        self.biomes_model = biomes_model

    def duplicate_asset(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str) -> dict:
        """
        Duplicates the given asset
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset

        Returns:

        """
        asset_data = self.get_asset_data(biome_name, layer_name, asset_name)
        asset_data = self.add_asset(biome_name, layer_name, asset_name, asset_data)

        return asset_data

    def add_asset(self, biome_name, layer_name, asset_name, asset_data=None):
        """
        Add an asset to the given layer from the given biome with the given asset_data
        It makes sure the asset_name is unique compared to the other assets of this layer, and if not, renames it
            biome_name: name of biome's layer
            layer_name: name of the layer to add the asset to
        dict asset_data: asset data
            asset_name: name of the asset to add
        :Returns: asset data
        :rtype: dict
        """

        if not asset_data:
            asset_data = self.get_default_asset_data(asset_name)
        assets_data = self.get_assets_data(biome_name, layer_name)
        asset_unique_name = model_utils.make_name_unique(asset_name, assets_data)
        asset_data["name"] = asset_unique_name
        assets_data[asset_unique_name] = asset_data

        return asset_data

    def rename_asset(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            new_asset_name: str) -> dict:
        """
        Removes the asset_name key and move all of its data to new_asset_name key for the given layer
        Args:
            biome_name: layer's biome name
            layer_name: asset's layer name
            asset_name: name of asset to rename
            new_asset_name: new name for the asset
        Returns:
            new asset data
        """
        asset_data = self.get_asset_data(biome_name, layer_name, asset_name)
        self.remove_asset(biome_name, layer_name, asset_name)
        new_asset_data = self.add_asset(biome_name, layer_name, new_asset_name, asset_data)

        return new_asset_data

    def remove_asset(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str):
        """
        Removes asset from model
        Args:
            biome_name: name of layer's biome
            layer_name: name of asset's layer
            asset_name: name of asset to remove
        """

        assets_data = self.get_assets_data(biome_name, layer_name)
        assets_data.pop(asset_name)

    def set_asset_visibility(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            visibility: bool):
        """
        Sets visibility data to given asset in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            visibility: visibility state
        """
        asset_data = self.get_asset_data(biome_name, layer_name, asset_name)
        asset_data["visible"] = visibility

    def set_asset_data(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            asset_data: dict):
        """
        Sets asset data of the given asset, contained in the given layer from the given biome.
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            asset_data: asset's data
        """
        assets_data = self.get_assets_data(biome_name, layer_name)
        assets_data[asset_name] = asset_data

    def set_assets_data(
            self,
            biome_name: str,
            layer_name: str,
            assets_data: dict):
        """
        Sets assets data to the given layer, contained in the given biome
        Args:
            biome_name: name of biome
            layer_name: name of layer
            assets_data: assets' data
        """
        layer_data = self.get_layer_data(biome_name, layer_name)
        layer_data["assets"] = assets_data

    def set_asset_probability(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            value: int):
        """
        Sets asset probability
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            value: asset's probability
        """
        asset_data = self.get_asset_data(biome_name, layer_name, asset_name)
        asset_data["probability"] = value

    def set_asset_display(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            value: bool):
        """
        Set asset display
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            value: asset display value
        """
        asset_data = self.get_asset_data(biome_name, layer_name, asset_name)
        asset_data["display"] = value

    def set_subdiv_type(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            value: int):
        """
        Sets arnold subdiv type
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            value: subdiv type value (combo box index value)
        """
        arnold_data = self.get_asset_arnold_data(biome_name, layer_name, asset_name)
        arnold_data["type"] = value

    def set_subdiv_iterations(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            value: int):
        """
        Sets arnold subdiv iterations
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            value: subdiv iteration value
        """
        arnold_data = self.get_asset_arnold_data(biome_name, layer_name, asset_name)
        arnold_data["iterations"] = value

    def set_subdiv_adaptive_error(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            value: float):
        """
        Sets arnold subdiv adaptive error
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            value: subdiv adaptive error
        """
        arnold_data = self.get_asset_arnold_data(biome_name, layer_name, asset_name)
        arnold_data["adaptive_error"] = value

    def set_subdiv_adaptive_metric(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            value: int):
        """
        Sets arnold subdiv adaptive metric
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            value: subdiv adaptive metric value (combo box index value)
        """
        arnold_data = self.get_asset_arnold_data(biome_name, layer_name, asset_name)
        arnold_data["adaptive_metric"] = value

    def set_subdiv_adaptive_space(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            value: int):
        """
        Sets arnold subdiv adaptive space
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            value: subdiv adaptive space (combo box index value)
        """
        arnold_data = self.get_asset_arnold_data(biome_name, layer_name, asset_name)
        arnold_data["adaptive_space"] = value

    def set_subdiv_frustum_ignore(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            value: bool):
        """
        Sets arnold subdiv frustum ignore
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            value: subdiv frustum ignore value
        """
        arnold_data = self.get_asset_arnold_data(biome_name, layer_name, asset_name)
        arnold_data["frustum_ignore"] = value

    def set_subdiv_uv_smoothing(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            value: int):
        """
        Sets arnold subdiv uv smoothing
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            value: subdiv uv smoothing value (combo box index value)
        """
        arnold_data = self.get_asset_arnold_data(biome_name, layer_name, asset_name)
        arnold_data["uv_smoothing"] = value

    def set_subdiv_smooth_derivs(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            value: bool):
        """
        Sets arnold subdiv derivs
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            value: subdiv smooth derivs value
        """
        arnold_data = self.get_asset_arnold_data(biome_name, layer_name, asset_name)
        arnold_data["smooth_derivs"] = value

    def set_displacement_padding(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            value: float):
        """
        Sets arnold displacement padding
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            value: displacement padding value
        """
        arnold_data = self.get_asset_arnold_data(biome_name, layer_name, asset_name)
        arnold_data["padding"] = value

    def set_displacement_height(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            value: float):
        """
        Sets arnold displacement height
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            value: displacement height value
        """
        arnold_data = self.get_asset_arnold_data(biome_name, layer_name, asset_name)
        arnold_data["height"] = value

    def set_displacement_zero_value(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            value: float):
        """
        Sets arnold displacement zero value
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            value: displacement zero value
        """
        arnold_data = self.get_asset_arnold_data(biome_name, layer_name, asset_name)
        arnold_data["zero_value"] = value

    def set_displacement_autobump(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            value: bool):
        """
        Sets arnold displacement autobump
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            value: displacement autobump value
        """
        arnold_data = self.get_asset_arnold_data(biome_name, layer_name, asset_name)
        arnold_data["autobump"] = value

    def set_displacement_autobump_visibility(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            value: int):
        """
        Sets arnold displacement autobump visibility
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            value: displacement autobump visibility value
        """
        arnold_data = self.get_asset_arnold_data(biome_name, layer_name, asset_name)
        arnold_data["autobump_visibility"] = value

    def set_normals_smoothing(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            value: bool):
        """
        Sets arnold normals smoothing
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            value: normals smoothing value
        """
        arnold_data = self.get_asset_arnold_data(biome_name, layer_name, asset_name)
        arnold_data["smoothing"] = value

    def get_asset_meshes(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str) -> List[str]:
        """
        Gets asset meshes of given asset
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset

        Returns:
            List of meshes names
        """
        return self.get_asset_data(biome_name, layer_name, asset_name)["meshes"]

    def get_asset_display(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str) -> int:
        """
        Gets asset display
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset

        Returns:
            Asset display value index (combo box index value)
        """
        return self.get_asset_data(biome_name, layer_name, asset_name)["display"]

    def add_asset_mesh(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            mesh_name: str):
        """
        Adds a mesh to an asset
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            mesh_name: name of mesh
        """
        self.get_asset_data(biome_name, layer_name, asset_name)["meshes"].append(mesh_name)

    def remove_asset_mesh(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            mesh_name: str):
        """
        Removes a mesh from an asset
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            mesh_name: name of mesh
        """
        self.get_asset_meshes(biome_name, layer_name, asset_name).remove(mesh_name)

    def get_assets_data(
            self,
            biome_name: str,
            layer_name: str) -> dict:
        """
        Gets all assets data from a layer
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            All assets data of layer
        """
        layer_data = self.get_layer_data(biome_name, layer_name)
        return layer_data["assets"]

    def get_asset_data(self, biome_name, layer_name, asset_name):
        """
        Gets data of an asset
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
        Returns:
            Data of asset
        """
        return self.get_assets_data(biome_name, layer_name)[asset_name]

    def get_asset_arnold_data(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str) -> dict:
        """
        Gets arnold data of asset
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset

        Returns:
            Arnold data of asset
        """
        return self.get_asset_data(biome_name, layer_name, asset_name)["arnold"]

    def set_asset_arnold_data(
            self,
            biome_name: str,
            layer_name: str,
            asset_name: str,
            arnold_data: dict):
        """
        Sets arnold data of asset
        Args:
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
            arnold_data: arnold data
        """
        asset_data = self.get_asset_data(biome_name, layer_name, asset_name)
        asset_data["arnold"] = arnold_data

    def get_default_asset_data(
            self,
            asset_name: str) -> dict:
        """
        Gets default asset data
        Args:
            asset_name: name of asset

        Returns:
            Default asset data
        """
        return {
            "visible": True,
            "display": 0,
            "name": asset_name,
            "probability": 100,
            "meshes": [],
            "arnold": self.get_default_asset_arnold_data()
        }

    @staticmethod
    def get_default_asset_arnold_data() -> dict:
        """
        Gets default asset arnold data
        Returns:
            Default asset arnold data
        """
        return {
            "type": 1,
            "iterations": 0,
            "adaptive_error": 0,
            "adaptive_metric": 0,
            "adaptive_space": 0,
            "frustum_ignore": False,
            "uv_smoothing": 0,
            "smooth_derivs": False,
            "padding": 0,
            "height": 0,
            "zero_value": 0,
            "autobump": False,
            "autobump_visibility": False,
            "smoothing": False

        }

    def get_layer_data(self, biome_name, layer_name):
        return self.biomes_model.get_layer_data(biome_name, layer_name)

