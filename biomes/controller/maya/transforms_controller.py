from .utils import bifrost_utils, biomes_utils
from biomes.utils import math_utils


class TransformsController:
    def __init__(self, biomes_controller, model):
        self.biomes_controller = biomes_controller
        self.model = model

    def get_transforms_data(self, biome_name, layer_name):
        return self.model.get_layer_transforms_data(biome_name, layer_name)

    def get_layer_translate_enabled(self, biome_name, layer_name):
        return self.model.get_layer_translate_enabled(biome_name, layer_name)

    def get_layer_translate_min(self, biome_name, layer_name):
        return self.model.get_layer_translate_min(biome_name, layer_name)

    def get_layer_translate_max(self, biome_name, layer_name):
        return self.model.get_layer_translate_max(biome_name, layer_name)

    def get_layer_rotate_enabled(self, biome_name, layer_name):
        return self.model.get_layer_rotate_enabled(biome_name, layer_name)

    def get_layer_rotate_min(self, biome_name, layer_name):
        return self.model.get_layer_rotate_min(biome_name, layer_name)

    def get_layer_rotate_max(self, biome_name, layer_name):
        return self.model.get_layer_rotate_max(biome_name, layer_name)

    def get_layer_scale_enabled(self, biome_name, layer_name):
        return self.model.get_layer_scale_enabled(biome_name, layer_name)

    def get_layer_scale_min_uniform(self, biome_name, layer_name):
        return self.model.get_layer_scale_min_uniform(biome_name, layer_name)

    def get_layer_scale_max_uniform(self, biome_name, layer_name):
        return self.model.get_layer_scale_max_uniform(biome_name, layer_name)

    def get_layer_scale_min(self, biome_name, layer_name):
        return self.model.get_layer_scale_min(biome_name, layer_name)

    def get_layer_scale_max(self, biome_name, layer_name):
        return self.model.get_layer_scale_max(biome_name, layer_name)

    def set_layer_translate_enabled(self, biome_name, layer_name, enabled):
        self.model.set_layer_translate_enabled(biome_name, layer_name, enabled)
        self._set_layer_translate_enabled(biome_name, layer_name, enabled)

    def set_layer_translate_min(self, biome_name, layer_name, vector):
        self.model.set_layer_translate_min(biome_name, layer_name, vector)
        self._set_layer_translate_min(biome_name, layer_name, vector)

    def set_layer_translate_max(self, biome_name, layer_name, vector):
        self.model.set_layer_translate_max(biome_name, layer_name, vector)
        self._set_layer_translate_max(biome_name, layer_name, vector)

    def set_layer_rotate_enabled(self, biome_name, layer_name, enabled):
        self.model.set_layer_rotate_enabled(biome_name, layer_name, enabled)
        self._set_layer_rotate_enabled(biome_name, layer_name, enabled)

    def set_layer_rotate_min(self, biome_name, layer_name, vector):
        self.model.set_layer_rotate_min(biome_name, layer_name, vector)
        self._set_layer_rotate_min(biome_name, layer_name, vector)

    def set_layer_rotate_max(self, biome_name, layer_name, vector):
        self.model.set_layer_rotate_max(biome_name, layer_name, vector)
        self._set_layer_rotate_max(biome_name, layer_name, vector)

    def set_layer_scale_enabled(self, biome_name, layer_name, enabled):
        self.model.set_layer_scale_enabled(biome_name, layer_name, enabled)
        self._set_layer_scale_enabled(biome_name, layer_name, enabled)

    def set_layer_scale_uniform(self, biome_name, layer_name, uniform):
        self.model.set_layer_scale_uniform(biome_name, layer_name, uniform)
        self._set_layer_scale_uniform(biome_name, layer_name, uniform)

    def set_layer_scale_min_uniform(self, biome_name, layer_name, value):
        self.model.set_layer_scale_min_uniform(biome_name, layer_name, value)
        self._set_layer_scale_min_uniform(biome_name, layer_name, value)

    def set_layer_scale_max_uniform(self, biome_name, layer_name, value):
        self.model.set_layer_scale_max_uniform(biome_name, layer_name, value)
        self._set_layer_scale_max_uniform(biome_name, layer_name, value)

    def set_layer_scale_min(self, biome_name, layer_name, vector):
        self.model.set_layer_scale_min(biome_name, layer_name, vector)
        self._set_layer_scale_min(biome_name, layer_name, vector)

    def set_layer_scale_max(self, biome_name, layer_name, vector):
        self.model.set_layer_scale_max(biome_name, layer_name, vector)
        self._set_layer_scale_max(biome_name, layer_name, vector)

    def get_layer_transforms_data(self, biome_name, layer_name):
        return self.model.get_layer_transforms_data(biome_name, layer_name)

    def set_layer_transforms_data(self, biome_name, layer_name, transforms_data):
        translate_data = transforms_data["translate"]
        rotate_data = transforms_data["rotate"]
        scale_data = transforms_data["scale"]

        self._set_layer_translate_enabled(biome_name, layer_name, translate_data["enabled"])
        self._set_layer_translate_min(biome_name, layer_name, translate_data["min"])
        self._set_layer_translate_max(biome_name, layer_name, translate_data["max"])

        self._set_layer_rotate_enabled(biome_name, layer_name, rotate_data["enabled"])
        self._set_layer_rotate_min(biome_name, layer_name, rotate_data["min"])
        self._set_layer_rotate_max(biome_name, layer_name, rotate_data["max"])

        self._set_layer_scale_enabled(biome_name, layer_name, scale_data["enabled"])
        self._set_layer_scale_min_uniform(biome_name, layer_name, scale_data["min_uniform"])
        self._set_layer_scale_max_uniform(biome_name, layer_name, scale_data["max_uniform"])

    def get_layer_transforms_data_from_scene(self, biome_name, layer_name):
        transforms_data = self.model.get_default_transforms_data()

        translate_data = transforms_data["translate"]
        rotate_data = transforms_data["rotate"]
        scale_data = transforms_data["scale"]

        translate_data["enabled"] = self._get_layer_translate_enabled(biome_name, layer_name)
        translate_data["min"] = self._get_layer_translate_min(biome_name, layer_name)
        translate_data["max"] = self._get_layer_translate_max(biome_name, layer_name)

        rotate_data["enabled"] = self._get_layer_rotate_enabled(biome_name, layer_name)
        rotate_data["min"] = self._get_layer_rotate_min(biome_name, layer_name)
        rotate_data["max"] = self._get_layer_rotate_max(biome_name, layer_name)

        scale_data["enabled"] = self._get_layer_scale_enabled(biome_name, layer_name)
        scale_data["uniform"] = self._get_layer_scale_uniform(biome_name, layer_name)
        scale_data["min_uniform"] = self._get_layer_scale_min_uniform(biome_name, layer_name)
        scale_data["max_uniform"] = self._get_layer_scale_max_uniform(biome_name, layer_name)
        scale_data["min"] = self._get_layer_scale_min(biome_name, layer_name)
        scale_data["max"] = self._get_layer_scale_max(biome_name, layer_name)

        transforms_data["translate"] = translate_data
        transforms_data["rotate"] = rotate_data
        transforms_data["scale"] = scale_data

        return transforms_data

    @staticmethod
    def _get_layer_translate_enabled(biome_name, layer_name):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return math_utils.string_to_bool(bifrost_utils.get_port_value(
            scatter_graph_path, "/randomize_point_translation_on_off", "value"
        ))

    @staticmethod
    def _get_layer_translate_min(biome_name, layer_name):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return bifrost_utils.get_port_value(scatter_graph_path, "/randomize_point_translation", "min")

    @staticmethod
    def _get_layer_translate_max(biome_name, layer_name):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return bifrost_utils.get_port_value(scatter_graph_path, "/randomize_point_translation", "max")

    @staticmethod
    def _get_layer_rotate_enabled(biome_name, layer_name):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return math_utils.string_to_bool(bifrost_utils.get_port_value(
            scatter_graph_path, "/randomize_point_rotation_on_off", "condition"
        ))

    @staticmethod
    def _get_layer_rotate_min(biome_name, layer_name):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return math_utils.radians_to_degrees(
            bifrost_utils.get_port_value(scatter_graph_path, "/randomize_point_rotation", "min_radians"))

    @staticmethod
    def _get_layer_rotate_max(biome_name, layer_name):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return math_utils.radians_to_degrees(
            bifrost_utils.get_port_value(scatter_graph_path, "/randomize_point_rotation", "max_radians"))

    @staticmethod
    def _get_layer_scale_enabled(biome_name, layer_name):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return math_utils.string_to_bool(bifrost_utils.get_port_value(
            scatter_graph_path, "/randomize_point_scale_on_off", "condition"
        ))

    @staticmethod
    def _get_layer_scale_uniform(biome_name, layer_name):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return math_utils.string_to_bool(bifrost_utils.get_port_value(
            scatter_graph_path, "/scale_uniform", "condition"
        ))

    @staticmethod
    def _get_layer_scale_min_uniform(biome_name, layer_name):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return bifrost_utils.get_port_value(scatter_graph_path, "/randomize_point_scale", "min")

    @staticmethod
    def _get_layer_scale_max_uniform(biome_name, layer_name):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return bifrost_utils.get_port_value(scatter_graph_path, "/randomize_point_scale", "max")

    @staticmethod
    def _get_layer_scale_min(biome_name, layer_name):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        x = bifrost_utils.get_port_value(scatter_graph_path, "/randomize_point_scale_x", "min")
        y = bifrost_utils.get_port_value(scatter_graph_path, "/randomize_point_scale_y", "min")
        z = bifrost_utils.get_port_value(scatter_graph_path, "/randomize_point_scale_z", "min")
        return x, y, z

    @staticmethod
    def _get_layer_scale_max(biome_name, layer_name):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        x = bifrost_utils.get_port_value(scatter_graph_path, "/randomize_point_scale_x", "max")
        y = bifrost_utils.get_port_value(scatter_graph_path, "/randomize_point_scale_y", "max")
        z = bifrost_utils.get_port_value(scatter_graph_path, "/randomize_point_scale_z", "max")
        return x, y, z

    @staticmethod
    def _set_layer_translate_enabled(biome_name, layer_name, enabled):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            scatter_graph_path,
            "/randomize_point_translation_on_off",
            "value",
            math_utils.bool_to_string(enabled)
        )

    @staticmethod
    def _set_layer_translate_min(biome_name, layer_name, vector):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            scatter_graph_path,
            "/randomize_point_translation",
            "min",
            "{{{}, {}, {}}}".format(vector[0], vector[1], vector[2]))

    @staticmethod
    def _set_layer_translate_max(biome_name, layer_name, vector):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            scatter_graph_path,
            "/randomize_point_translation",
            "max",
            "{{{}, {}, {}}}".format(vector[0], vector[1], vector[2])
        )

    @staticmethod
    def _set_layer_rotate_enabled(biome_name, layer_name, enabled):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            scatter_graph_path,
            "/randomize_point_rotation_on_off",
            "condition",
            math_utils.bool_to_string(enabled)
        )

    @staticmethod
    def _set_layer_rotate_min(biome_name, layer_name, vector):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        radians = math_utils.degrees_to_radians(vector)
        bifrost_utils.set_port_value(
            scatter_graph_path,
            "/randomize_point_rotation",
            "min_radians",
            "{{{}, {}, {}}}".format(
                radians[0],
                radians[1],
                radians[2],
            )
        )

    @staticmethod
    def _set_layer_rotate_max(biome_name, layer_name, vector):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        degrees = math_utils.degrees_to_radians(vector)
        bifrost_utils.set_port_value(
            scatter_graph_path,
            "/randomize_point_rotation",
            "max_radians",
            "{{{}, {}, {}}}".format(
                degrees[0],
                degrees[1],
                degrees[2],
            )
        )

    @staticmethod
    def _set_layer_scale_uniform(biome_name, layer_name, uniform):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            scatter_graph_path,
            "/scale_uniform",
            "condition",
            math_utils.bool_to_string(uniform)
        )

    @staticmethod
    def _set_layer_scale_enabled(biome_name, layer_name, enabled):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            scatter_graph_path,
            "/randomize_point_scale_on_off",
            "condition",
            math_utils.bool_to_string(enabled)
        )

    @staticmethod
    def _set_layer_scale_min_uniform(biome_name, layer_name, value):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            scatter_graph_path,
            "/randomize_point_scale",
            "min",
            value
        )

    @staticmethod
    def _set_layer_scale_max_uniform(biome_name, layer_name, value):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            scatter_graph_path,
            "/randomize_point_scale",
            "max",
            value
        )

    @staticmethod
    def _set_layer_scale_min(biome_name, layer_name, vector):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        x_value = vector[0]
        y_value = vector[1]
        z_value = vector[2]

        for axis, value in zip(("x", "y", "z"), (x_value, y_value, z_value)):
            bifrost_utils.set_port_value(
                scatter_graph_path,
                "/randomize_point_scale_{}".format(axis),
                "min",
                value
            )

    @staticmethod
    def _set_layer_scale_max(biome_name, layer_name, vector):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        x_value = vector[0]
        y_value = vector[1]
        z_value = vector[2]

        for axis, value in zip(("x", "y", "z"), (x_value, y_value, z_value)):
            bifrost_utils.set_port_value(
                scatter_graph_path,
                "/randomize_point_scale_{}".format(axis),
                "max",
                value
            )
