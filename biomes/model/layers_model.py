import random
from . import model_utils


class LayersModel:

    def __init__(self, biomes_model):
        """
        Args:
            biomes_model: Biomes model
        """
        self.biomes_model = biomes_model

    def add_layer(
            self,
            biome_name: str,
            layer_name: str,
            layer_data: dict = None) -> dict:
        """
        Add a layer to the given biome with the given layer name and layer data
        it makes sure the layer_name is unique compared to the other layers of its biome, and if not, renames it
        Args:
            biome_name: name of the biome to add the layer to
            layer_name: name of the new layer
            layer_data: layer data (optional)

        Returns:
            layer data
        """
        if not layer_data:
            layer_data = self.get_default_layer_data(layer_name)
        layers_data = self.get_layers_data(biome_name)
        layer_unique_name = model_utils.make_name_unique(layer_name, layers_data)
        layer_data["name"] = layer_unique_name
        if layer_data["scattering"]["seed"] == 0:
            layer_data["scattering"]["seed"] = random.randrange(0, 1000000)
        layers_data[layer_unique_name] = layer_data
        return layer_data

    def duplicate_layer(self, biome_name: str, layer_name: str) -> dict:
        """
        Duplicates the given layer
        Args:
            biome_name: name of the biome of the duplicated layer
            layer_name: name of the layer to duplicate
        Returns:
            layer data
        """
        layer_data = self.get_layer_data(biome_name, layer_name).copy()
        layer_data = self.add_layer(biome_name, layer_name, layer_data)
        return layer_data

    def rename_layer(
            self,
            biome_name: str,
            layer_name: str,
            new_layer_name: str) -> dict:
        """
        Removes the layer_name key and move all of its data to new_layer_name key under given biome name
        Args:
            biome_name: name of the biome the layer belongs
            layer_name: name of the layer to rename
            new_layer_name: new name of the layer
        Returns:
            new layer data
        """
        layer_data = self.get_layer_data(biome_name, layer_name)
        self.remove_layer(biome_name, layer_name)
        new_layer_data = self.add_layer(biome_name, new_layer_name, layer_data)
        return new_layer_data

    def remove_layer(
            self,
            biome_name: str,
            layer_name: str):
        """
        Remove layer from model
        Args:
            biome_name: name of layer's biome
            layer_name: name of layer to remove
        """
        layers_data = self.get_layers_data(biome_name)
        layers_data.pop(layer_name)

    def set_layer_visibility(
            self,
            biome_name: str,
            layer_name: str,
            visibility: bool):
        """
        Sets visibility data to given layer in model
        Args:
            biome_name: layer's biome
            layer_name: name of layer
            visibility: visibility state
        """
        layer_data = self.get_layer_data(biome_name, layer_name)
        layer_data["visible"] = visibility

    def set_layer_data(
            self,
            biome_name: str,
            layer_name: str,
            layer_data: dict):
        """
        Sets layer data of the given layer contained in the given biome
        Args:
            biome_name: name of biome
            layer_name: name of layer
            layer_data: layer's data
        """
        biome_data = self.biomes_model.get_biome_data(biome_name)
        biome_data["layers"][layer_name] = layer_data

    def set_layers_data(
            self,
            biome_name: str,
            layers_data: str):
        """
        Sets layers data to the given biome name
        Args:
            biome_name: name of biome
            layers_data:
        """
        biome_data = self.biomes_model.get_biome_data(biome_name)
        biome_data["layers"] = layers_data

    def get_layers_data(
            self,
            biome_name: str) -> dict:
        """
        Gets layers data from biome name
        Args:
            biome_name: name of the biome to get layers data from

        Returns:
            layers data
        """
        if not biome_name:
            return dict()
        return self.biomes_model.get_biome_data(biome_name)["layers"]

    def get_layer_data(
            self,
            biome_name: str,
            layer_name: str) -> dict:
        """
        Gets data of a layer
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Data of layer
        """
        return self.get_layers_data(biome_name)[layer_name]

    def get_default_layer_data(
            self,
            layer_name: str) -> dict:
        """
        Gets default layer data
        Args:
            layer_name: name of layer

        Returns:
            Default layer data
        """
        return {
            "name": layer_name,
            "visible": True,
            "assets": {},
            "surfaces": self.biomes_model.surfaces.get_default_surfaces_data(),
            "scattering": self.biomes_model.scattering.get_default_scattering_data(),
            "transforms": self.biomes_model.transforms.get_default_transforms_data(),
            "mask": self.biomes_model.masks.get_default_mask_data()
        }
