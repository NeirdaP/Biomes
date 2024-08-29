from typing import Tuple


class TransformsModel:

    def __init__(self, biomes_model):
        """
        Args:
            biomes_model: Biomes model
        """
        self.biomes_model = biomes_model

    def set_layer_translate_enabled(
            self,
            biome_name: str,
            layer_name: str,
            enabled: bool):
        """
        Sets translate enabled data to given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
            enabled: True will be enabled, False disabled
        """
        translate_data = self.get_layer_translate_data(biome_name, layer_name)
        translate_data["enabled"] = enabled

    def set_layer_translate_min(
            self,
            biome_name: str,
            layer_name: str,
            vector: Tuple[float, float, float]):
        """
        Sets translate min data to given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
            vector: transform min data (x, y, z)
        """
        translate_data = self.get_layer_translate_data(biome_name, layer_name)
        translate_data["min"] = vector

    def set_layer_translate_max(
            self,
            biome_name: str,
            layer_name: str,
            vector: Tuple[float, float, float]):
        """
        Sets translate max data to given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
            vector: transform max data (x, y, z)
        """
        translate_data = self.get_layer_translate_data(biome_name, layer_name)
        translate_data["max"] = vector

    def set_layer_rotate_enabled(
            self,
            biome_name: str,
            layer_name: str,
            enabled: bool):
        """
        Sets rotate enabled data to given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
            enabled: True will be enabled, False disabled
        """
        rotate_data = self.get_layer_rotate_data(biome_name, layer_name)
        rotate_data["enabled"] = enabled

    def set_layer_rotate_min(
            self,
            biome_name: str,
            layer_name: str,
            vector: Tuple[float, float, float]):
        """
        Sets rotate min data to given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
            vector: rotate min data (x, y, z)
        """
        rotate_data = self.get_layer_rotate_data(biome_name, layer_name)
        rotate_data["min"] = vector

    def set_layer_rotate_max(
            self,
            biome_name: str,
            layer_name: str,
            vector: Tuple[float, float, float]):
        """
        Sets rotate max data to given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
            vector: rotate max data (x, y, z)
        """
        rotate_data = self.get_layer_rotate_data(biome_name, layer_name)
        rotate_data["max"] = vector

    def set_layer_scale_enabled(
            self,
            biome_name: str,
            layer_name: str,
            enabled: bool):
        """
        Sets scale enabled data to given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
            enabled: True will be enabled, False disabled
        """
        scale_data = self.get_layer_scale_data(biome_name, layer_name)
        scale_data["enabled"] = enabled

    def set_layer_scale_uniform(
            self,
            biome_name: str,
            layer_name: str,
            uniform: bool):
        """
        Sets uniform data to given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
            uniform: True will be uniform, False non-uniform
        """
        scale_data = self.get_layer_scale_data(biome_name, layer_name)
        scale_data["uniform"] = uniform

    def set_layer_scale_min_uniform(
            self,
            biome_name: str,
            layer_name: str,
            value: float):
        """
        Sets scale min data to given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: scale min data
        """
        scale_data = self.get_layer_scale_data(biome_name, layer_name)
        scale_data["min_uniform"] = value

    def set_layer_scale_max_uniform(
            self,
            biome_name: str,
            layer_name: str,
            value: float):
        """
        Sets scale max uniform data to given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: scale max data
        """
        scale_data = self.get_layer_scale_data(biome_name, layer_name)
        scale_data["max_uniform"] = value

    def set_layer_scale_min(
            self,
            biome_name: str,
            layer_name: str,
            vector: Tuple[float, float, float]):
        """
        Sets scale min data to given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
            vector: scale min uniform data
        """
        scale_data = self.get_layer_scale_data(biome_name, layer_name)
        scale_data["min"] = vector

    def set_layer_scale_max(
            self,
            biome_name: str,
            layer_name: str,
            vector: Tuple[float, float, float]):
        """
        Sets scale max data to given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
            vector: scale max uniform data
        """
        scale_data = self.get_layer_scale_data(biome_name, layer_name)
        scale_data["max"] = vector

    def get_layer_translate_data(
            self,
            biome_name: str,
            layer_name: str) -> dict:
        """
        Gets translate data from given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
        :Returns: translate data
        :rtype: dict
        """
        transforms_data = self.get_layer_transforms_data(biome_name, layer_name)
        return transforms_data["translate"]

    def get_layer_rotate_data(
            self,
            biome_name: str,
            layer_name: str) -> dict:
        """
        Gets rotate data from given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Rotate data

        """
        transforms_data = self.get_layer_transforms_data(biome_name, layer_name)
        return transforms_data["rotate"]

    def get_layer_scale_data(
            self,
            biome_name: str,
            layer_name: str) -> dict:
        """
        Gets scale data from given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Scale data
        """
        transforms_data = self.get_layer_transforms_data(biome_name, layer_name)
        return transforms_data["scale"]

    def get_layer_translate_enabled(
            self,
            biome_name: str,
            layer_name: str) -> bool:
        """
        Gets translate enabled data from given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Translate enabled
        """
        translate_data = self.get_layer_translate_data(biome_name, layer_name)
        return translate_data["enabled"]

    def get_layer_translate_min(
            self,
            biome_name: str,
            layer_name: str) -> Tuple[float, float, float]:
        """
        Gets translate min data from given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Translate min data
        """
        translate_data = self.get_layer_translate_data(biome_name, layer_name)
        return translate_data["min"]

    def get_layer_translate_max(
            self,
            biome_name: str,
            layer_name: str) -> Tuple[float, float, float]:
        """
        Gets translate min data from given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Translate max data
        """
        translate_data = self.get_layer_translate_data(biome_name, layer_name)
        return translate_data["max"]

    def get_layer_rotate_enabled(
            self,
            biome_name: str,
            layer_name: str) -> bool:
        """
        Gets rotate enabled data from given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Rotate enabled data
        """
        rotate_data = self.get_layer_rotate_data(biome_name, layer_name)
        return rotate_data["enabled"]

    def get_layer_rotate_min(
            self,
            biome_name: str,
            layer_name: str) -> Tuple[float, float, float]:
        """
        Gets rotate min data from given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Rotate min data
        """
        rotate_data = self.get_layer_rotate_data(biome_name, layer_name)
        return rotate_data["min"]

    def get_layer_rotate_max(
            self,
            biome_name: str,
            layer_name: str) -> Tuple[float, float, float]:
        """
        Gets rotate max data from given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Rotate max data
        """
        rotate_data = self.get_layer_rotate_data(biome_name, layer_name)
        return rotate_data["max"]

    def get_layer_scale_enabled(
            self,
            biome_name: str,
            layer_name: str) -> bool:
        """
        Gets scale enabled data from given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Enabled data
        """
        scale_data = self.get_layer_scale_data(biome_name, layer_name)
        return scale_data["enabled"]

    def get_layer_scale_min_uniform(
            self,
            biome_name: str,
            layer_name: str) -> float:
        """
        Gets scale min uniform data from given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Scale min uniform data
        """
        scale_data = self.get_layer_scale_data(biome_name, layer_name)
        return scale_data["min_uniform"]

    def get_layer_scale_max_uniform(
            self,
            biome_name: str,
            layer_name: str) -> float:
        """
        Gets scale max uniform data from given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Scale max uniform data
        """
        scale_data = self.get_layer_scale_data(biome_name, layer_name)
        return scale_data["max_uniform"]

    def get_layer_scale_min(
            self,
            biome_name: str,
            layer_name: str) -> Tuple[float, float, float]:
        """
        Gets scale min data from given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Scale min data
        """
        scale_data = self.get_layer_scale_data(biome_name, layer_name)
        return scale_data["min"]

    def get_layer_scale_max(
            self,
            biome_name: str,
            layer_name: str) -> Tuple[float, float, float]:
        """
        Gets scale max data from given layer in model
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Scale min data
        """
        scale_data = self.get_layer_scale_data(biome_name, layer_name)
        return scale_data["max"]

    def get_layer_transforms_data(
            self,
            biome_name: str,
            layer_name: str) -> dict:
        """
        Gets transforms data of layer
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Transforms data of layer
        """
        return self.biomes_model.get_layer_data(biome_name, layer_name)["transforms"]

    def set_layer_transforms_data(
            self,
            biome_name: str,
            layer_name: str,
            transforms_data: dict):
        """
        Sets transform data of asset
        Args:
            biome_name: name of biome
            layer_name: name of layer
            transforms_data: transforms data

        Returns:

        """
        layer_data = self.biomes_model.get_layer_data(biome_name, layer_name)
        layer_data["transforms"] = transforms_data

    def set_layer_translate_data(
            self,
            biome_name: str,
            layer_name: str,
            translate_data: dict):
        """
        Sets translate data of layer
        Args:
            biome_name: name of biome
            layer_name: name of layer
            translate_data: translate data
        """
        transforms_data = self.get_layer_transforms_data(biome_name, layer_name)
        transforms_data["translate"] = translate_data

    def set_layer_rotate_data(
            self,
            biome_name: str,
            layer_name: str,
            rotate_data: dict):
        """
        Sets rotate data of layer
        Args:
            biome_name: name of biome
            layer_name: name of layer
            rotate_data: rotate data
        """
        transforms_data = self.get_layer_transforms_data(biome_name, layer_name)
        transforms_data["rotate"] = rotate_data

    def set_layer_scale_data(
            self,
            biome_name: str,
            layer_name: str,
            scale_data: dict):
        """
        Sets scale data of layer
        Args:
            biome_name: name of biome
            layer_name: name of layer
            scale_data: scale data
        """
        transforms_data = self.get_layer_transforms_data(biome_name, layer_name)
        transforms_data["scale"] = scale_data

    @staticmethod
    def get_default_transforms_data() -> dict:
        """
        Gets default transforms data
        Returns:
            Default transforms data
        """
        return {
            "translate": {
                "enabled": False,
                "min": (0, 0, 0),
                "max": (0, 0, 0)},
            "rotate": {
                "enabled": False,
                "min": (0, 0, 0),
                "max": (0, 0, 0)},
            "scale": {
                "enabled": False,
                "uniform": True,
                "min": (1, 1, 1),
                "max": (1, 1, 1),
                "min_uniform": 1,
                "max_uniform": 1
            },
        }
