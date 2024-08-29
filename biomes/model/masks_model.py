from . import model_utils


class MasksModel:
    def __init__(self, biomes_model):
        """
        Args:
            biomes_model: Biomes model
        """
        self.biomes_model = biomes_model

    def add_texture(
            self,
            biome_name: str,
            layer_name: str,
            texture_name: str,
            file_node: str,
            texture_data: dict = None) -> dict:
        """
        Args:
            biome_name: name of biome
            layer_name: name of layer
            texture_name: name of texture
            file_node: name of the file node representing the texture in the scene
            texture_data: texture data

        Returns:
            Added texture data
        """
        if not texture_data:
            texture_data = self.get_default_texture_data(texture_name, file_node)
        textures_data = self.get_textures_data(biome_name, layer_name)
        texture_unique_name = model_utils.make_name_unique(texture_name, textures_data)
        texture_data["name"] = texture_unique_name
        textures_data[texture_unique_name] = texture_data
        self.set_textures_data(biome_name, layer_name, textures_data)
        return texture_data

    def rename_texture(
            self,
            biome_name: str,
            layer_name: str,
            texture_name: str,
            new_texture_name: str) -> dict:
        """
        Removes the texture_name key and move all of its data to new_texture_name key for the given layer
        Args:
            biome_name: layer's biome name
            layer_name: asset's layer name
            texture_name: name of texture to rename
            new_texture_name: new name for the texture
        Returns:
            new texture data
        """

        texture_data = self.get_texture_data(biome_name, layer_name, texture_name)
        self.remove_texture(biome_name, layer_name, texture_name)
        new_texture_data = self.add_texture(biome_name, layer_name, new_texture_name, texture_data)

        return new_texture_data

    def remove_texture(
            self,
            biome_name: str,
            layer_name: str,
            texture_name: str):
        """
        Removes given texture from model
        Args:
            biome_name: name of biome
            layer_name: name of layer
            texture_name: name of texture
        """
        textures_data = self.get_textures_data(biome_name, layer_name)
        textures_data.pop(texture_name)
        self.set_textures_data(biome_name, layer_name, textures_data)

    def set_spatial_gradient(
            self,
            biome_name: str,
            layer_name: str,
            value: bool):
        """
        Sets spatial gradient
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: spatial gradient value
        """
        mask_data = self.get_mask_data(biome_name, layer_name)
        mask_data["spatial_gradient"] = value

    def set_spatial_gradient_cull(
            self,
            biome_name: str,
            layer_name: str,
            value: bool):
        """
        Sets spatial gradient cull
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: spatial gradient cull value
        """
        mask_data = self.get_mask_data(biome_name, layer_name)
        mask_data["spatial_gradient_cull"] = value

    def set_spatial_gradient_scale(
            self,
            biome_name: str,
            layer_name: str,
            value: bool):
        """
        Sets spatial gradient scale
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: spatial gradient scale value
        """
        mask_data = self.get_mask_data(biome_name, layer_name)
        mask_data["spatial_gradient_scale"] = value

    def set_noise_enabled(
            self,
            biome_name: str,
            layer_name: str,
            value: bool):
        """
        Sets noise enabled
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: noise enabled value
        """
        mask_data = self.get_mask_data(biome_name, layer_name)
        mask_data["noise_enabled"] = value

    def set_noise_display(
            self,
            biome_name: str,
            layer_name: str,
            value: bool):
        """
        Sets noise display
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: noise display value
        """
        mask_data = self.get_mask_data(biome_name, layer_name)
        mask_data["noise_display"] = value

    def set_magnitude(
            self,
            biome_name: str,
            layer_name: str,
            value: float):
        """
        Sets noise magnitude
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: noise magnitude value
        """
        mask_data = self.get_mask_data(biome_name, layer_name)
        mask_data["magnitude"] = value

    def set_num_frequencies(
            self,
            biome_name: str,
            layer_name: str,
            value: float):
        """
        Sets noise num frequencies
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: noise num frequencies

        Returns:

        """
        mask_data = self.get_mask_data(biome_name, layer_name)
        mask_data["num_frequencies"] = value

    def set_frequency(
            self,
            biome_name: str,
            layer_name: str,
            value: float):
        """
        Sets noise frequency
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: noise frequency value
        """
        mask_data = self.get_mask_data(biome_name, layer_name)
        mask_data["frequency"] = value

    def set_ratio(
            self,
            biome_name: str,
            layer_name: str,
            value: float):
        """
        Sets noise ratio
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: noise ratio value
        """
        mask_data = self.get_mask_data(biome_name, layer_name)
        mask_data["ratio"] = value

    def set_frequency_ratio(
            self,
            biome_name: str,
            layer_name: str,
            value: float):
        """
        Sets frequency ratio
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: frequency ratio value
        """
        mask_data = self.get_mask_data(biome_name, layer_name)
        mask_data["frequency_ratio"] = value

    def set_time(
            self,
            biome_name: str,
            layer_name: str,
            value: float):
        """
        Sets noise time value
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: noise time value
        """
        mask_data = self.get_mask_data(biome_name, layer_name)
        mask_data["time"] = value

    def set_time_ratio(
            self,
            biome_name: str,
            layer_name: str,
            value: float):
        """
        Sets noise time ratio
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: noise time ratio value
        """
        mask_data = self.get_mask_data(biome_name, layer_name)
        mask_data["time_ratio"] = value

    def set_noise_seed(
            self,
            biome_name: str,
            layer_name: str,
            value: float):
        """
        Sets noise seed
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: noise seed value
        """
        mask_data = self.get_mask_data(biome_name, layer_name)
        mask_data["noise_seed"] = value

    def set_textures_enabled(
            self,
            biome_name: str,
            layer_name: str,
            value: bool):
        """
        Sets textures enabled
        Args:
            biome_name: name of biome
            layer_name: name of layer
            value: textures enabled value
        """
        mask_data = self.get_mask_data(biome_name, layer_name)
        mask_data["textures_enabled"] = value

    def get_spatial_gradient(
            self,
            biome_name: str,
            layer_name: str) -> bool:
        """
        Gets spatial radient
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Spatial gradient value
        """
        return self.get_mask_data(biome_name, layer_name)["spatial_gradient"]

    def get_spatial_gradient_cull(
            self,
            biome_name: str,
            layer_name: str) -> bool:
        """
        Gets spatial gradient cull
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Spatial gradient cull value
        """
        return self.get_mask_data(biome_name, layer_name)["spatial_gradient_cull"]

    def get_spatial_gradient_scale(
            self,
            biome_name: str,
            layer_name: str) -> bool:
        """
        Gets spatial gradient scale
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Spatial gradient scale value
        """
        return self.get_mask_data(biome_name, layer_name)["spatial_gradient_scale"]

    def get_noise_enabled(
            self,
            biome_name: str,
            layer_name: str) -> bool:
        """
        Gets noise enabled
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Noise enabled value
        """
        return self.get_mask_data(biome_name, layer_name)["noise_enabled"]

    def get_noise_display(
            self,
            biome_name: str,
            layer_name: str) -> bool:
        """
        Gets noise display
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Noise display value
        """
        return self.get_mask_data(biome_name, layer_name)["noise_display"]

    def get_magnitude(
            self,
            biome_name: str,
            layer_name: str) -> float:
        """
        Gets noise magnitude
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Noise magnitude value
        """
        return self.get_mask_data(biome_name, layer_name)["magnitude"]

    def get_num_frequencies(
            self,
            biome_name: str,
            layer_name: str) -> float:
        """
        Gets noise num frequencies
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Num frequencies value
        """
        return self.get_mask_data(biome_name, layer_name)["num_frequencies"]

    def get_frequency(self, biome_name, layer_name):
        """
        Gets noise frequency
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Noise frequency value
        """
        return self.get_mask_data(biome_name, layer_name)["frequency"]

    def get_ratio(
            self,
            biome_name: str,
            layer_name: str) -> float:
        """
        Gets noise ratio
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Noise ratio value
        """
        return self.get_mask_data(biome_name, layer_name)["ratio"]

    def get_frequency_ratio(
            self,
            biome_name: str,
            layer_name: str) -> float:
        """
        Gets noise frequency ratio
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Noise frequency ratio value
        """
        return self.get_mask_data(biome_name, layer_name)["frequency_ratio"]

    def get_time(
            self,
            biome_name: str,
            layer_name: str) -> float:
        """
        Gets noise time
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Noise time value
        """
        return self.get_mask_data(biome_name, layer_name)["time"]

    def get_time_ratio(
            self,
            biome_name: str,
            layer_name: str) -> float:
        """
        Gets noise time ratio
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Noise time ratio value
        """
        return self.get_mask_data(biome_name, layer_name)["time_ratio"]

    def get_noise_seed(
            self,
            biome_name: str,
            layer_name: str) -> float:
        """
        Gets noise seed
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Noise seed value
        """
        return self.get_mask_data(biome_name, layer_name)["noise_seed"]

    def get_textures_enabled(
            self,
            biome_name: str,
            layer_name: str) -> bool:
        """
        Gets textures enabled
        Args:
            biome_name: name of biome
            layer_name: name of layer

        Returns:
            Textures enabled value

        """
        return self.get_mask_data(biome_name, layer_name)["textures_enabled"]

    def get_mask_data(
            self,
            biome_name: str,
            layer_name: str) -> dict:
        """
        Gets mask data of a layer
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Mask data of layer
        """
        return self.biomes_model.get_layer_data(biome_name, layer_name)["mask"]

    def get_textures_data(
            self,
            biome_name: str,
            layer_name: str) -> dict:
        """
        Gets textures data of a layer
        Args:
            biome_name: name of biome
            layer_name: name of layer
        Returns:
            Textures data of layer
        """
        return self.get_mask_data(biome_name, layer_name)["textures"]

    def get_texture_data(self, biome_name, layer_name, texture_name):
        """
        Gets data of texture
        Args:
            biome_name: name of biome
            layer_name: name of layer
            texture_name: name of texture

        Returns:
            Data of texture
        """
        return self.get_textures_data(biome_name, layer_name)[texture_name]

    def set_mask_data(
            self,
            biome_name: str,
            layer_name: str,
            mask_data: dict):
        """
        Sets mask data of layer
        Args:
            biome_name: name of biome
            layer_name: name of layer
            mask_data: mask data
        """
        layer_data = self.biomes_model.get_layer_data(biome_name, layer_name)
        layer_data["mask"] = mask_data

    def set_textures_data(
            self,
            biome_name: str,
            layer_name: str,
            textures_data: dict):
        """
        Sets textures data of layer
        Args:
            biome_name: name of biome
            layer_name: name of layer
            textures_data: textures data
        """
        mask_data = self.get_mask_data(biome_name, layer_name)
        mask_data["textures"] = textures_data

    @staticmethod
    def get_default_texture_data(
            texture_name: str,
            file_node: str = None) -> dict:
        """
        Gets default textures data
        Args:
            texture_name: name of texture
            file_node: name of file node

        Returns:
            Default texture data
        """
        return {
            "name": texture_name,
            "file_node": file_node
        }

    def get_default_mask_data(self) -> dict:
        """
        Gets default mask data
        Returns:
            Default mask data
        """
        return {
            "spatial_gradient": False,
            "spatial_gradient_cull": True,
            "spatial_gradient_scale": True,
            "noise_enabled": False,
            "noise_display": False,
            "magnitude": 1,
            "num_frequencies": 3,
            "frequency": 0.5,
            "ratio": 0.5,
            "frequency_ratio": 0.5,
            "time": 0,
            "time_ratio": 1.5,
            "noise_seed": 0,
            "textures_enabled": False,
            "textures": self.get_default_textures_data()
        }

    @staticmethod
    def get_default_textures_data():
        """
        Gets default textures data
        Returns:
            Default texture data
        """
        return {}
