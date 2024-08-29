import maya.cmds as cmds
from .utils import bifrost_utils, biomes_utils, maya_utils
from biomes.utils import math_utils


class ScatteringController:
    def __init__(self, biomes_controller, model):
        self.biomes_controller = biomes_controller
        self.model = model

    def get_scattering_data(self, biome_name, layer_name):
        return self.model.get_scattering_data(biome_name, layer_name)

    def get_scatter_mode(self, biome_name, layer_name):
        return self.model.get_scatter_mode(biome_name, layer_name)

    def get_amount_mode(self, biome_name, layer_name):
        return self.model.get_amount_mode(biome_name, layer_name)

    def get_amount(self, biome_name, layer_name):
        return self.model.get_amount(biome_name, layer_name)

    def get_max_amount(self, biome_name, layer_name):
        return self.model.get_max_amount(biome_name, layer_name)

    def get_seed(self, biome_name, layer_name):
        return self.model.get_seed(biome_name, layer_name)

    def get_cull_overlapping(self, biome_name, layer_name):
        return self.model.get_cull_overlapping(biome_name, layer_name)

    def get_overlapping_radius(self, biome_name, layer_name):
        return self.model.get_overlapping_radius(biome_name, layer_name)

    def get_viewport_display(self, biome_name, layer_name):
        return self.model.get_viewport_display(biome_name, layer_name)

    def get_frustum_culling(self, biome_name, layer_name):
        return self.model.get_frustum_culling(biome_name, layer_name)

    def get_camera(self, biome_name, layer_name):
        return self.model.get_camera(biome_name, layer_name)

    def get_frustum_offset(self, biome_name, layer_name):
        return self.model.get_frustum_offset(biome_name, layer_name)

    def get_frustum_display(self, biome_name, layer_name):
        return self.model.get_frustum_display(biome_name, layer_name)

    def set_scatter_mode(self, biome_name, layer_name, index):
        self.model.set_scatter_mode(biome_name, layer_name, index)
        self._set_scatter_mode(biome_name, layer_name, index)

    def set_amount_mode(self, biome_name, layer_name, index):
        self.model.set_amount_mode(biome_name, layer_name, index)
        self._set_amount_mode(biome_name, layer_name, index)

    def set_amount(self, biome_name, layer_name, value):
        self.model.set_amount(biome_name, layer_name, value)
        self._set_amount(biome_name, layer_name, value)

    def set_max_amount(self, biome_name, layer_name, value):
        self.model.set_max_amount(biome_name, layer_name, value)
        self._set_max_amount(biome_name, layer_name, value)

    def set_seed(self, biome_name, layer_name, value):
        self.model.set_seed(biome_name, layer_name, value)
        self._set_seed(biome_name, layer_name, value)

    def set_cull_overlapping(self, biome_name, layer_name, value):
        self.model.set_cull_overlapping(biome_name, layer_name, value)
        self._set_cull_overlapping(biome_name, layer_name, value)

    def set_overlapping_radius(self, biome_name, layer_name, value):
        self.model.set_overlapping_radius(biome_name, layer_name, value)
        self._set_overlapping_radius(biome_name, layer_name, value)

    def set_viewport_display(self, biome_name, layer_name, value):
        self.model.set_viewport_display(biome_name, layer_name, value)
        self._set_viewport_display(biome_name, layer_name, value)

    def set_frustum_culling(self, biome_name, layer_name, value):
        self.model.set_frustum_culling(biome_name, layer_name, value)
        self._set_frustum_culling(biome_name, layer_name, value)

    def set_camera(self, biome_name, layer_name, value):
        self.model.set_camera(biome_name, layer_name, value)
        self._set_camera(biome_name, layer_name, value)

    def set_frustum_offset(self, biome_name, layer_name, value):
        self.model.set_frustum_offset(biome_name, layer_name, value)
        self._set_frustum_offset(biome_name, layer_name, value)

    def set_display_frustum(self, biome_name, layer_name, value):
        self.model.set_frustum_display(biome_name, layer_name, value)
        self._set_frustum_display(biome_name, layer_name, value)

    def set_layer_scattering_data(self, biome_name, layer_name, scattering_data):
        self._set_scatter_mode(biome_name, layer_name, scattering_data["scatter_mode"])
        self._set_amount_mode(biome_name, layer_name, scattering_data["amount_mode"])
        self._set_amount(biome_name, layer_name, scattering_data["amount"])
        self._set_max_amount(biome_name, layer_name, scattering_data["max_amount"])
        self._set_seed(biome_name, layer_name, scattering_data["seed"])
        self._set_cull_overlapping(biome_name, layer_name, scattering_data["cull_overlapping"])
        self._set_overlapping_radius(biome_name, layer_name, scattering_data["overlapping_radius"])
        self._set_camera(biome_name, layer_name, scattering_data["camera"])

    def get_layer_scattering_data_from_scene(self, biome_name, layer_name):
        scattering_data = self.model.get_default_scattering_data()

        scattering_data["scatter_mode"] = self._get_scatter_mode(biome_name, layer_name)
        scattering_data["amount_mode"] = self._get_amount_mode(biome_name, layer_name)
        scattering_data["amount"] = self._get_amount(biome_name, layer_name)
        scattering_data["max_amount"] = self._get_max_amount(biome_name, layer_name)
        scattering_data["seed"] = self._get_seed(biome_name, layer_name)
        scattering_data["cull_overlapping"] = self._get_cull_overlapping(biome_name, layer_name)
        scattering_data["overlapping_radius"] = self._get_overlapping_radius(biome_name, layer_name)
        scattering_data["viewport_display"] = self._get_viewport_display(biome_name, layer_name)
        scattering_data["frustum_culling"] = self._get_frustum_culling(biome_name, layer_name)
        scattering_data["camera"] = self._get_camera(biome_name, layer_name)
        scattering_data["frustum_offset"] = self._get_frustum_offset(biome_name, layer_name)
        scattering_data["frustum_display"] = self._get_frustum_display(biome_name, layer_name)
        return scattering_data

    @staticmethod
    def _set_scatter_mode(biome_name, layer_name, index):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(scatter_graph_path, "/scatter_points", "scatter_mode", index)

    @staticmethod
    def _set_amount_mode(biome_name, layer_name, index):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(scatter_graph_path, "/scatter_points", "amount_mode", index)

    @staticmethod
    def _set_amount(biome_name, layer_name, value):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(scatter_graph_path, "/scatter_points", "amount", value)

    @staticmethod
    def _set_max_amount(biome_name, layer_name, value):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(scatter_graph_path, "/scatter_points", "max_number", int(value))

    @staticmethod
    def _set_seed(biome_name, layer_name, value):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(scatter_graph_path, "/scatter_points", "seed", value)

    @staticmethod
    def _set_cull_overlapping(biome_name, layer_name, value):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            scatter_graph_path,
            "/scatter_points",
            "cull_overlapping",
            math_utils.bool_to_string(value)
        )

    @staticmethod
    def _set_overlapping_radius(biome_name, layer_name, value):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(scatter_graph_path, "/scatter_points", "overlapping_radius", value)

    @staticmethod
    def _set_viewport_display(biome_name, layer_name, value):
        instantiate_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(instantiate_graph_path, "/viewport_display", "value", value)

    @staticmethod
    def _set_frustum_culling(biome_name, layer_name, value):
        instantiate_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            instantiate_graph_path,
            "/frustum_culling_on_off",
            "condition",
            math_utils.bool_to_string(value)
        )

    @staticmethod
    def _set_camera(biome_name, layer_name, value):
        instantiate_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        camera = None
        matching_transforms = cmds.ls(value, type="transform", l=True)
        for transform in matching_transforms:
            shape = cmds.listRelatives(transform, s=True, f=True)
            if not shape:
                continue
            if cmds.objectType(shape[0]) == "camera":
                camera = shape[0]
                break

        if not camera:
            return

        cmds.connectAttr(
            "{}.worldMatrix[0]".format(camera),
            "{}.camera_transform".format(instantiate_graph_path),
            force=True
            )

        cmds.connectAttr(
            "{}.verticalFilmAperture".format(camera),
            "{}.vertical_aperture".format(instantiate_graph_path),
            force=True
        )

        cmds.connectAttr(
            "{}.horizontalFilmAperture".format(camera),
            "{}.horizontal_aperture".format(instantiate_graph_path),
            force=True
        )

        cmds.connectAttr(
            "{}.focalLength".format(camera),
            "{}.focal".format(instantiate_graph_path),
            force=True
        )

        cmds.connectAttr(
            "{}.farClipPlane".format(camera),
            "{}.far_clip_distance".format(instantiate_graph_path),
            force=True
        )

        cmds.connectAttr(
            "{}.nearClipPlane".format(camera),
            "{}.near_clip_distance".format(instantiate_graph_path),
            force=True
        )

    @staticmethod
    def _set_frustum_offset(biome_name, layer_name, value):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(graph_path, "/make_frustum/frustum_culling_offset", "value", value)

    @staticmethod
    def _set_frustum_display(biome_name, layer_name, value):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            graph_path,
            "/frustum_display_on_off",
            "condition",
            math_utils.bool_to_string(value)
        )

    @staticmethod
    def _get_scatter_mode(biome_name, layer_name):
        scatter_graph = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return int(bifrost_utils.get_port_value(scatter_graph, "/scatter_points", "scatter_mode"))

    @staticmethod
    def _get_amount_mode(biome_name, layer_name):
        scatter_graph = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return int(bifrost_utils.get_port_value(scatter_graph, "/scatter_points", "amount_mode"))

    @staticmethod
    def _get_amount(biome_name, layer_name):
        scatter_graph = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return float(bifrost_utils.get_port_value(scatter_graph, "/scatter_points", "amount"))

    @staticmethod
    def _get_max_amount(biome_name, layer_name):
        scatter_graph = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return float(bifrost_utils.get_port_value(scatter_graph, "/scatter_points", "max_number"))

    @staticmethod
    def _get_seed(biome_name, layer_name):
        scatter_graph = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return float(bifrost_utils.get_port_value(scatter_graph, "/scatter_points", "seed"))

    @staticmethod
    def _get_cull_overlapping(biome_name, layer_name):
        scatter_graph = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return bifrost_utils.get_port_value(scatter_graph, "/scatter_points", "cull_overlapping") == "1"

    @staticmethod
    def _get_overlapping_radius(biome_name, layer_name):
        scatter_graph = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        return float(bifrost_utils.get_port_value(scatter_graph, "/scatter_points", "overlapping_radius"))

    @staticmethod
    def _get_viewport_display(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return float(bifrost_utils.get_port_value(layer_graph_path, "/viewport_display", "value"))

    @staticmethod
    def _get_frustum_culling(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return math_utils.string_to_bool(
            bifrost_utils.get_port_value(layer_graph_path, "/frustum_culling_on_off", "condition")
        )

    @staticmethod
    def _get_camera(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)

        connections = cmds.listConnections("{}.camera_transform".format(layer_graph_path))
        if connections:
            return connections[0]

    @staticmethod
    def _get_frustum_offset(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)

        return bifrost_utils.get_port_value(layer_graph_path, "/make_frustum/frustum_culling_offset", "value")

    @staticmethod
    def _get_frustum_display(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)

        return math_utils.string_to_bool(
            bifrost_utils.get_port_value(
                layer_graph_path,
                "/frustum_display_on_off",
                "condition"
            )
        )

    @staticmethod
    def get_available_cameras():
        return maya_utils.get_available_cameras()

