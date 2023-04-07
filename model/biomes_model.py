from collections import defaultdict


class BiomesModel(object):
    """
    Biome Model
    Structure:
    {
    "biome_name_1":
        {
        "layers":
            {
            "layer_name_1":
                {
                "name": layer_name_1,
                "visible": True}
            "layer_name_2:
                {
                name: "layer_name_2",
                "visible": False
            }
        }
    }
    """
    DEFAULT_LAYER_NAME = "new_layer"

    def __init__(self):
        super().__init__()
        self.biomes = defaultdict(dict)

    def add_biome(self, biome_name, biome_data=None):
        """
        :param str biome_name: name of new biome
        :param list(dict) biome_data: biome data (optional)
        """
        if not biome_data:
            biome_data = self.get_default_biome_data()
        self.biomes[biome_name] = biome_data

    def add_layer(self, biome_name, layer_name, layer_data=None):
        """
        Add a layer to the given biome with the given layer name and layer data
        Makes sure the layer_name is unique compared to the other layers of its biome, and if not, renames it
        :param str biome_name: name of the biome to add the layer to
        :param str layer_name: name of the new layer
        :param dict layer_data: layer data (optional)
        :return: layer data
        :rtype: dict
        """
        if not layer_data:
            layer_data = self.get_default_layer_data(layer_name)
        layers_data = self.get_layers_data(biome_name)
        layer_unique_name = self.make_layer_name_unique(layer_name, layers_data)
        layer_data["name"] = layer_unique_name
        layers_data[layer_unique_name] = layer_data
        self.set_layers_data(biome_name, layers_data)
        return layer_data

    def rename_biome(self, biome_name, new_biome_name):
        """
        Removes the biome_name key and move all of its data to new_biome_name
        :param str biome_name: name of the biome to rename
        :param str new_biome_name: new name of the biome
        :return: new name
        :rtype: str
        """
        biome_data = self.get_biome_data(biome_name)
        self.remove_biome(biome_name)
        self.add_biome(new_biome_name, biome_data)

    def rename_layer(self, biome_name, layer_name, new_layer_name):
        """
        Removes the layer_name key and move all of its data to new_layer_name key under given biome name
        :param str biome_name: name of the biome the layer belongs
        :param str layer_name: name of the layer to rename
        :param str new_layer_name: new name of the layer
        :return: new layer data
        :rtype: dict
        """
        layer_data = self.get_layer_data(biome_name, layer_name)
        self.remove_layer(biome_name, layer_name)
        new_layer_data = self.add_layer(biome_name, new_layer_name, layer_data)
        return new_layer_data

    def remove_biome(self, biome_name):
        """
        Remove biome from model
        :param str biome_name: name of biome to remove
        """
        self.biomes.pop(biome_name)

    def remove_layer(self, biome_name, layer_name):
        """
        Remove layer from model
        :param str biome_name: name of layer's biome
        :param str layer_name: name of layer to remove
        """
        layers_data = self.get_layers_data(biome_name)
        layers_data.pop(layer_name)
        self.set_layers_data(biome_name, layers_data)

    def set_layer_visibility(self, biome_name, layer_name, visibility):
        """
        Set visibility data to given layer in model
        :param str biome_name: layer's biome
        :param str layer_name: name of layer to unhide
        :param bool visibility: visibility state
        """
        layer_data = self.get_layer_data(biome_name, layer_name)
        layer_data["visible"] = visibility
        self.set_layer_data(biome_name, layer_name, layer_data)

    def set_layers_data(self, biome_name, layers_data):
        biome_data = self.get_biome_data(biome_name)
        biome_data["layers"] = layers_data
        self.set_biome_data(biome_name, biome_data)

    def set_layer_data(self, biome_name, layer_name, layer_data):
        biome_data = self.get_biome_data(biome_name)
        biome_data["layers"][layer_name] = layer_data
        self.set_biome_data(biome_name, biome_data)

    def set_biome_data(self, biome_name, biome_data):
        self.biomes[biome_name] = biome_data

    @staticmethod
    def make_layer_name_unique(layer_name, layers_data):
        """
        :param str layer_name: name of the layer
        :param dict layers_data: name of layers already contained in the biome model
        :return: layer new name
        :rtype: str
        """
        unique_name = layer_name[:]
        i = 1
        while unique_name in layers_data.keys():
            unique_name = layer_name + str(i)
            i += 1

        return unique_name

    def get_biomes_data(self):
        return self.biomes

    def get_biomes_names(self):
        return self.biomes.keys()

    def get_layers_data(self, biome_name):
        if not biome_name:
            return dict()
        return self.get_biome_data(biome_name)["layers"]

    def get_layer_data(self, biome_name, layer_name):
        return self.get_layers_data(biome_name)[layer_name]

    def get_biome_data(self, biome_name):
        if not biome_name:
            return dict()
        return self.biomes[biome_name]

    def get_default_biome_data(self):
        """
        Gets the default layer's data for the given layer name
        :param str name: name of the layer to initialize default data
        :return: default layer's data
        :rtype: dict
        """
        return {"layers": {}}

    def get_default_layer_data(self, layer_name):
        return {"visible": True, "name": layer_name}

    def biome_exists(self, biome_name):
        """
        Checks if given biome name exists
        :param str biome_name: biome name
        :return: True or False
        :rtype: bool
        """
        return self.biomes.get(biome_name)

