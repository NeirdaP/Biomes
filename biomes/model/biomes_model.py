from . import model_utils
from .layers_model import LayersModel
from .assets_model import AssetsModel
from .surfaces_model import SurfacesModel
from .scattering_model import ScatteringModel
from .transforms_model import TransformsModel
from .masks_model import MasksModel


class BiomesModel:
    """
    Biomes Model
    """

    def __init__(self):
        super().__init__()
        self.biomes = {}
        self._layers_model = LayersModel(self)
        self._assets_model = AssetsModel(self)
        self._masks_model = MasksModel(self)
        self._scattering_model = ScatteringModel(self)
        self._surfaces_model = SurfacesModel(self)
        self._transforms_model = TransformsModel(self)

    @property
    def layers(self):
        return self._layers_model

    @property
    def assets(self):
        return self._assets_model

    @property
    def masks(self):
        return self._masks_model

    @property
    def scattering(self):
        return self._scattering_model

    @property
    def surfaces(self):
        return self._surfaces_model

    @property
    def transforms(self):
        return self._transforms_model

    def add_biome(self, biome_name, biome_data=None):
        """
            biome_name: name of new biome
        list(dict) biome_data: biome data (optional)
        """
        if not biome_data:
            biome_data = self.get_default_biome_data()
        self.biomes[biome_name] = biome_data
        return biome_data

    def rename_biome(self, biome_name, new_biome_name):
        """
        Removes the biome_name key and move all of its data to new_biome_name
            biome_name: name of the biome to rename
            new_biome_name: new name of the biome
        :Returns: new name
        :rtype: str
        """

        biome_data = self.get_biome_data(biome_name)
        self.remove_biome(biome_name)
        self.add_biome(new_biome_name, biome_data)

    def remove_biome(self, biome_name: str):
        """
        Remove biome from model
        Args:
            biome_name: name of biome to remove
        """
        self.biomes.pop(biome_name)

    def set_biome_data(
            self,
            biome_name: str,
            biome_data: dict):
        """
        Sets biome data to the given biome
        Args:
            biome_name: name of biome
            biome_data: biome data
        """
        self.biomes[biome_name] = biome_data

    def reset_biomes_data(self):
        """
        Resets all biomes data
        """
        self.biomes = {}

    def get_biomes_data(self) -> dict:
        """
        Gets biomes data
        Returns:
            All biomes data
        """
        return self.biomes

    def get_biomes_names(self) -> list:
        """
        Gets all biomes names
        Returns:
            List of all biomes names
        """
        return list(self.biomes.keys())

    def get_biome_data(
            self,
            biome_name: str) -> dict:
        """
        Gets biome data
        Args:
            biome_name: name of biome
        Returns:
            Data of biome
        """
        if not biome_name:
            return self.get_default_biome_data()
        return self.biomes[biome_name]

    def biome_exists(self, biome_name: str) -> bool:
        """
        Checks if given biome name exists
        Args:
            biome_name: biome name
        Returns:
            True if biomes exists, else False
        """
        return self.biomes.get(biome_name)

    def get_layer_data(self, biome_name, layer_name):
        return self.layers.get_layer_data(biome_name, layer_name)

    @staticmethod
    def get_default_biome_data() -> dict:
        """
        Gets the default layer's data for the given layer name
        Returns:
            Default biome data
        """
        return {"layers": {}, "surfaces": {}}

