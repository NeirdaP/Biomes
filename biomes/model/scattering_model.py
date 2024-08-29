from . import model_utils


class ScatteringModel:
    """
    Scattering model
    """
    def __init__(self, biomes_model):
        """
        Args:
            biomes_model: Biomes model
        """
        self.biomes_model = biomes_model

    def set_scatter_mode(
            self,
            biome_name: str,
            layer_name: str,
            index: int):
        """
        Sets scatter mode of the given layer, contained in the given biome
        Args:
            biome_name: name of biome
            layer_name: name of layer
            index: scatter mode index
        """
        scattering_data = self.get_scattering_data(biome_name, layer_name)
        scattering_data["scatter_mode"] = index

    def set_amount_mode(
            self,
            biome_name: str,
            layer_name: str,
            index: int):
        """
        Sets scattering amount mode to the given layer, contained in the given asset
        Args:
            biome_name: name of biome
            layer_name: name of layer
            index: amount mode index
        """
        scattering_data = self.get_scattering_data(biome_name, layer_name)
        scattering_data["amount_mode"] = index

    def set_amount(
            self,
            biome_name: str,
            layer_name: str,
            value: int):
        """
        Sets scattering amount
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: amount value
        """
        scattering_data = self.get_scattering_data(biome_name, layer_name)
        scattering_data["amount"] = value

    def set_max_amount(
            self,
            biome_name: str,
            layer_name: str,
            value: int):
        """
        Sets scattering max amount
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: max amount value
        """
        scattering_data = self.get_scattering_data(biome_name, layer_name)
        scattering_data["max_amount"] = value

    def set_seed(
            self,
            biome_name: str,
            layer_name: str,
            value: int):
        """
        Sets scattering seed
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: seed value
        """
        scattering_data = self.get_scattering_data(biome_name, layer_name)
        scattering_data["seed"] = value

    def set_cull_overlapping(
            self,
            biome_name: str,
            layer_name: str,
            value: bool):
        """
        Sets scattering cull overlapping
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: cull overlapping value
        """
        scattering_data = self.get_scattering_data(biome_name, layer_name)
        scattering_data["cull_overlapping"] = value

    def set_overlapping_radius(
            self,
            biome_name: str,
            layer_name: str,
            value: float):
        """
        Sets scattering overlapping radius
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: overlapping radius value
        """
        scattering_data = self.get_scattering_data(biome_name, layer_name)
        scattering_data["overlapping_radius"] = value

    def set_viewport_display(
            self,
            biome_name: str,
            layer_name: str,
            value: bool):
        """
        Sets viewport display
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: viewport display value
        """
        scattering_data = self.get_scattering_data(biome_name, layer_name)
        scattering_data["viewport_display"] = value

    def set_frustum_culling(
            self,
            biome_name: str,
            layer_name: str,
            value: bool):
        """
        Sets frustum culling
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: frustum culling value
        """
        scattering_data = self.get_scattering_data(biome_name, layer_name)
        scattering_data["frustum_culling"] = value

    def set_camera(
            self,
            biome_name: str,
            layer_name: str,
            value: str):
        """
        Sets frustum culling camera
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: camera value
        """
        scattering_data = self.get_scattering_data(biome_name, layer_name)
        scattering_data["camera"] = value

    def set_frustum_offset(
            self,
            biome_name: str,
            layer_name: str,
            value: float):
        """
        Sets frustum offset
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: frustum culling offset value
        """
        scattering_data = self.get_scattering_data(biome_name, layer_name)
        scattering_data["frustum_offset"] = value

    def set_frustum_display(
            self,
            biome_name: str,
            layer_name: str,
            value: bool):
        """
        Sets frustum display
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: frustum display value
        """
        scattering_data = self.get_scattering_data(biome_name, layer_name)
        scattering_data["frustum_display"] = value

    def get_scatter_mode(
            self,
            biome_name: str,
            layer_name: str) -> int:
        """
        Gets scatter mode
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Scatter mode index (combo box index)

        """
        return self.get_scattering_data(biome_name, layer_name)["scatter_mode"]

    def get_amount_mode(
            self,
            biome_name: str,
            layer_name: str) -> int:
        """
        Gets scattering amount mode
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Amount mode index (combo box index)
        """
        return self.get_scattering_data(biome_name, layer_name)["amount_mode"]

    def get_amount(
            self,
            biome_name: str,
            layer_name: str) -> int:
        """
        Gets scattering amount
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Scattering amount
        """
        return self.get_scattering_data(biome_name, layer_name)["amount"]

    def get_max_amount(
            self,
            biome_name: str,
            layer_name: str) -> int:
        """
        Gets scattering max amount
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Scattering max amount value

        """
        return self.get_scattering_data(biome_name, layer_name)["max_amount"]

    def get_seed(
            self,
            biome_name: str,
            layer_name: str) -> int:
        """
        Gets scattering seed
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Scattering seed value

        """
        return self.get_scattering_data(biome_name, layer_name)["seed"]

    def get_cull_overlapping(
            self,
            biome_name: str,
            layer_name: str) -> bool:
        """
        Gets scattering cull overlapping
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Scattering cull overlapping value

        """
        return self.get_scattering_data(biome_name, layer_name)["cull_overlapping"]

    def get_overlapping_radius(
            self,
            biome_name: str,
            layer_name: str) -> float:
        """
        Gets scattering overlapping radius
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Scattering overlapping radius
        """
        return self.get_scattering_data(biome_name, layer_name)["overlapping_radius"]

    def get_viewport_display(
            self,
            biome_name: str,
            layer_name: str) -> int:
        """
        Gets scattering viewport display
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Scattering viewport display
        """
        return self.get_scattering_data(biome_name, layer_name)["viewport_display"]

    def get_frustum_culling(
            self,
            biome_name: str,
            layer_name: str) -> bool:
        """
        Gets frustum culling
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Frustum culling value
        """
        return self.get_scattering_data(biome_name, layer_name)["frustum_culling"]

    def get_camera(
            self,
            biome_name: str,
            layer_name: str) -> str:
        """
        Gets camera
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Camera value
        """
        return self.get_scattering_data(biome_name, layer_name)["camera"]

    def get_frustum_offset(
            self,
            biome_name: str,
            layer_name: str) -> float:
        """
        Gets frustum offset
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Frustum offset value
        """
        return self.get_scattering_data(biome_name, layer_name)["frustum_offset"]

    def get_frustum_display(
            self,
            biome_name: str,
            layer_name: str) -> bool:
        """
        Gets frustum display
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Frustum display value

        """
        return self.get_scattering_data(biome_name, layer_name)["frustum_display"]

    def get_scattering_data(
            self,
            biome_name: str,
            layer_name: str) -> dict:
        """
        Gets scattering data of a layer
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Scattering data of layer
        """
        return self.biomes_model.get_layer_data(biome_name, layer_name)["scattering"]

    def set_scattering_data(
            self,
            biome_name: str,
            layer_name: str,
            scattering_data: dict):
        """
        Sets scattering data of layer
        Args:
            biome_name: name of biome
            layer_name: name of layer
            scattering_data: scattering data
        """
        layer_data = self.biomes_model.get_layer_data(biome_name, layer_name)
        layer_data["scattering"] = scattering_data

    @staticmethod
    def get_default_scattering_data():
        """
        Gets default scattering data
        Returns:
            Default scattering data
        """
        scattering_settings = {
            "scatter_mode": 0,
            "amount_mode": 1,
            "amount": 1000,
            "max_amount": 1000000,
            "seed": 0,
            "cull_overlapping": False,
            "overlapping_radius": 0.1,
            "viewport_display": 100,
            "frustum_culling": False,
            "camera": "persp",
            "frustum_offset": 0,
            "frustum_display": False
        }
        return scattering_settings
