from . import model_utils


class SurfacesModel:

    def __init__(self, biomes_model):
        """
        Args:
            biomes_model: Biomes model
        """
        self.biomes_model = biomes_model

    def get_biome_surfaces_data(
            self,
            biome_name: str) -> dict:
        """
        Gets biome surfaces data
        Args:
            biome_name: name of biome

        Returns:
            Biome surfaces data
        """
        return self.biomes_model.get_biome_data(biome_name)["surfaces"]

    def get_biome_surface_data(
            self,
            biome_name: str,
            surface_name: str) -> dict:
        """
        Gets biome surface data
        Args:
            biome_name: name of biome
            surface_name: name of surface

        Returns:
            Biome surface data
        """
        return self.get_biome_surfaces_data(biome_name)[surface_name]

    def get_layer_surfaces_data(
            self,
            biome_name: str,
            layer_name: str) -> dict:
        """
        Gets all layer surfaces data of given layer
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            All layer surfaces data
        """
        return self.biomes_model.get_layer_data(biome_name, layer_name)["surfaces"]

    def get_layer_surface_data(
            self,
            biome_name: str,
            layer_name: str,
            surface_name: str) -> dict:
        """
        Gets layer surface data
        Args:
            biome_name: name of biome
            layer_name: name of layer
            surface_name: name of surface

        Returns:
            Layer surface data
        """
        return self.get_layer_surfaces_data(biome_name, layer_name)[surface_name]

    def get_biome_surface_falloff(
            self,
            biome_name: str,
            surface_name: str) -> bool:
        """
        Gets biome surface falloff
        Args:
            biome_name: name of biome
            surface_name: name of surface

        Returns:
            Gets surface falloff
        """
        return self.get_biome_surface_data(biome_name, surface_name)["falloff"]

    def get_biome_surface_falloff_radius(
            self,
            biome_name: str,
            surface_name: str) -> float:
        """
        Gets biome surface falloff radius
        Args:
            biome_name: name of biome
            surface_name: name of surface

        Returns:
            Biome surface falloff radius value
        """
        return self.get_biome_surface_data(biome_name, surface_name)["falloff_radius"]

    def get_layer_surface_falloff(
            self,
            biome_name: str,
            layer_name: str,
            surface_name: str) -> bool:
        """
        Gets layer surface falloff
        Args:
            biome_name: name of biome
            layer_name: name of layer
            surface_name: name of surface

        Returns:
            Layer surface fallow value
        """
        return self.get_layer_surface_data(biome_name, layer_name, surface_name)["falloff"]

    def get_layer_surface_falloff_radius(
            self,
            biome_name: str,
            layer_name: str,
            surface_name: str) -> float:
        """
        Gets layer surface falloff radius
        Args:
            biome_name: biome name
            layer_name: layer name
            surface_name: surface name

        Returns:
            Layer surface falloff radius value
        """
        return self.get_layer_surface_data(biome_name, layer_name, surface_name)["falloff_radius"]

    def set_biome_surface_falloff(
            self,
            biome_name: str,
            surface_name: str,
            value: bool):
        """
        Sets biome surface falloff
        Args:
            biome_name: name of biome
            surface_name: name of surface
            value: falloff value
        """
        self.get_biome_surface_data(biome_name, surface_name)["falloff"] = value

    def set_biome_surface_falloff_radius(
            self,
            biome_name: str,
            surface_name: str,
            value: float):
        """
        Sets biome surface falloff radius
        Args:
            biome_name: name of biome
            surface_name: name of surface
            value: falloff radius value
        """
        self.get_biome_surface_data(biome_name, surface_name)["falloff_radius"] = value

    def set_layer_surface_falloff(
            self,
            biome_name: str,
            layer_name: str,
            surface_name: str,
            value: bool):
        """
        Sets layer surface falloff
        Args:
            biome_name: name of biome
            layer_name: name of layer
            surface_name: name of surface
            value: falloff value
        """
        self.get_layer_surface_data(biome_name, layer_name, surface_name)["falloff"] = value

    def set_layer_surface_falloff_radius(
            self,
            biome_name: str,
            layer_name: str,
            surface_name: str,
            value: float):
        """
        Sets layer surface falloff radius
        Args:
            biome_name: name of biome
            layer_name: name of layer
            surface_name: name of surface
            value: falloff radius value
        """
        self.get_layer_surface_data(biome_name, layer_name, surface_name)["falloff_radius"] = value

    def add_biome_surface(
            self,
            biome_name: str,
            surface_name: str,
            surface_data: dict = None) -> object:
        """
        Adds biome surface with given data
        Args:
            biome_name: name of biome
            surface_name: name of surface
            surface_data: surface data (optional)

        Returns:
            New surface data
        """
        if not surface_data:
            surface_data = self.get_default_biome_surface_data(surface_name)

        biome_surfaces_data = self.get_biome_surfaces_data(biome_name)
        surface_unique_name = model_utils.make_name_unique(surface_name, biome_surfaces_data)
        surface_data["name"] = surface_unique_name
        biome_surfaces_data[surface_unique_name] = surface_data

        biome_surfaces_data[surface_name] = surface_data

        return surface_data

    def add_layer_surface(
            self,
            biome_name: str,
            layer_name: str,
            surface_name: str,
            surface_data: dict) -> dict:
        """
        Adds layer surface with given data
        Args:
            biome_name: name of biome
            layer_name: name of layer
            surface_name: name of surface
            surface_data: surface data

        Returns:
            New layer data
        """
        if not surface_data:
            surface_data = self.get_default_layer_surface_data(surface_name)

        layer_surfaces_data = self.get_layer_surfaces_data(biome_name, layer_name)
        surface_unique_name = model_utils.make_name_unique(surface_name, layer_surfaces_data)
        surface_data["name"] = surface_unique_name
        layer_surfaces_data[surface_unique_name] = surface_data

        return surface_data

    def set_biome_surface_additive(
            self,
            biome_name: str,
            surface_name: str):
        """
        Sets biome surface in additive mode
        Args:
            biome_name: name of biome
            surface_name: name of surface
        """
        surface_data = self.get_biome_surface_data(biome_name, surface_name)
        surface_data["type"] = "additive"

    def set_biome_surface_subtractive(
            self,
            biome_name: str,
            surface_name: str):
        """
        Sets biome surface in subtractive mode
        Args:
            biome_name: name of biome
            surface_name: name of surface
        """
        surface_data = self.get_biome_surface_data(biome_name, surface_name)
        surface_data["type"] = "subtractive"

    def set_layer_surface_additive(
            self,
            biome_name: str,
            layer_name: str,
            surface_name: str):
        """
        Sets layer surface to additive mode
        Args:
            biome_name: name of biome
            layer_name: name of layer
            surface_name: name of surface
        """
        surface_data = self.get_layer_surface_data(biome_name, layer_name, surface_name)
        surface_data["type"] = "additive"

    def set_layer_surface_subtractive(
            self,
            biome_name: str,
            layer_name: str,
            surface_name: str):
        """
        Sets layer surface to subtractive mode
        Args:
            biome_name: name of biome
            layer_name: name of layer
            surface_name: name of surface
        """
        surface_data = self.get_layer_surface_data(biome_name, layer_name, surface_name)
        surface_data["type"] = "subtractive"

    def remove_biome_surface(
            self,
            biome_name: str,
            surface_name: str):
        """
        Removes a biome surface
        Args:
            biome_name: name of biome
            surface_name: name of surface
        """
        surface_data = self.get_biome_surface_data(biome_name, surface_name).copy()
        self.get_biome_surfaces_data(biome_name).pop(surface_name)

        return surface_data

    def remove_layer_surface(
            self,
            biome_name: str,
            layer_name: str,
            surface_name: str):
        """
        Removes a layer surface
        Args:
            biome_name: name of biome
            layer_name: name of layer
            surface_name: name of surface
        """
        removed_surface_data = self.get_layer_surfaces_data(biome_name, layer_name)[surface_name].copy()
        self.get_layer_surfaces_data(biome_name, layer_name).pop(surface_name)
        return removed_surface_data

    @staticmethod
    def get_default_surface_data(
            surface_name: str) -> dict:
        """
        Gets default surface data
        Args:
            surface_name: name of surface

        Returns:
            Default surface data
        """
        return {
            "parent": "biome",
            "name": surface_name,
            "type": "additive",
            "path": "",
            "falloff": True,
            "falloff_radius": 10
        }

    def get_default_biome_surface_data(
            self,
            surface_name: str) -> dict:
        """
        Gets default biome surface data
        Args:
            surface_name: name of surface

        Returns:
            Default biome surface data
        """
        surface_data = self.get_default_surface_data(surface_name)
        surface_data["parent"] = "biome"
        return surface_data

    def get_default_layer_surface_data(
            self,
            surface_name: str) -> dict:
        """
        Gets default layer surface data
        Args:
            surface_name: name of surface

        Returns:
            Default surface data
        """
        surface_data = self.get_default_surface_data(surface_name)
        surface_data["parent"] = "layer"
        return surface_data

    @staticmethod
    def get_default_surfaces_data() -> dict:
        """
        Gets default surfaces data
        Returns:
            Default surfaces data
        """
        return {}
