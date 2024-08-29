import maya.cmds as cmds
from .utils import bifrost_utils, biomes_utils, maya_utils
from biomes.utils import nomenclature, math_utils


class SurfacesController:
    def __init__(self, biomes_controller, model):
        """
        Args:
            biomes_controller (biomes.controller.maya.biomes_controller.MayaBiomesController): biomes controller
            model (biomes.model.surfaces_model.SurfacesModel): surfaces model
        """
        self.biomes_controller = biomes_controller
        self.model = model

    def add_biome_additive_surfaces(self, biome_name, surfaces_meshes):
        transforms = [cmds.listRelatives(mesh, p=True, f=True)[0] for mesh in surfaces_meshes]
        surfaces_data = {}
        for transform_path in transforms:
            surface_name = maya_utils.get_object_name_from_path(transform_path)
            surface_data = self.model.get_default_biome_surface_data(surface_name)
            surface_data = self.model.add_biome_surface(biome_name, surface_name, surface_data)
            surface_data["path"] = transform_path
            surfaces_data[surface_data["name"]] = surface_data
        self._add_biome_surfaces(biome_name, surfaces_data)

    def add_layer_additive_surfaces(self, biome_name, layer_name):
        """
        Called when add surface layer button is clicked in layer surfaces section of ui
        Args:
            biome_name: name of biome
            layer_name: name of layer
        """
        meshes = maya_utils.get_selected_meshes()
        transforms = [cmds.listRelatives(mesh, p=True, f=True)[0] for mesh in meshes]
        layer_surfaces_data = {}
        for transform_path in transforms:
            surface_name = maya_utils.get_object_name_from_path(transform_path)
            surface_data = self.model.get_default_layer_surface_data(surface_name)
            surface_data["path"] = transform_path
            surface_data = self.model.add_layer_surface(biome_name, layer_name, surface_name, surface_data)
            layer_surfaces_data[surface_data["name"]] = surface_data
        self._add_layer_surfaces(biome_name, layer_name, layer_surfaces_data)

    def remove_biome_surfaces(self, biome_name, surfaces_names):
        removed_surfaces_data = []
        for surface_name in surfaces_names:
            removed_surface_data = self.model.remove_biome_surface(biome_name, surface_name)
            removed_surfaces_data.append(removed_surface_data)
        self._remove_biome_surfaces(biome_name, removed_surfaces_data)

    def remove_layer_surfaces(self, biome_name, layer_name, surfaces_names):
        removed_surfaces_data = []
        for surface_name in surfaces_names:
            removed_surface_data = self.model.remove_layer_surface(biome_name, layer_name, surface_name)
            removed_surfaces_data.append(removed_surface_data)
        self._remove_layer_surfaces(biome_name, layer_name, removed_surfaces_data)

    @staticmethod
    def get_selected_meshes():
        return maya_utils.get_selected_meshes()

    def get_biome_surfaces_data(self, biome_name):
        return self.model.get_biome_surfaces_data(biome_name)

    def get_biome_surface_data(self, biome_name, surface_name):
        return self.model.get_biome_surface_data(biome_name, surface_name)

    def get_layer_surfaces_data(self, biome_name, layer_name):
        return self.model.get_layer_surfaces_data(biome_name, layer_name)

    def get_layer_surface_data(self, biome_name, layer_name, surface_name):
        return self.model.get_layer_surface_data(biome_name, layer_name, surface_name)

    def set_biome_surface_additive(self, biome_name, surface_name):
        self.model.set_biome_surface_additive(biome_name, surface_name)
        surface_data = self.model.get_biome_surface_data(biome_name, surface_name)
        self._set_biome_surface_additive(biome_name, surface_data)

    def set_biome_surface_subtractive(self, biome_name, surface_name):
        self.model.set_biome_surface_subtractive(biome_name, surface_name)
        surface_data = self.model.get_biome_surface_data(biome_name, surface_name)
        self._set_biome_surface_subtractive(biome_name, surface_data)

    def set_layer_surface_additive(self, biome_name, layer_name, surface_name):
        self.model.set_layer_surface_additive(biome_name, layer_name, surface_name)
        surface_data = self.model.get_layer_surface_data(biome_name, layer_name, surface_name)
        self._set_layer_surface_additive(biome_name, layer_name, surface_data)

    def set_layer_surface_subtractive(self, biome_name, layer_name, surface_name):
        self.model.set_layer_surface_subtractive(biome_name, layer_name, surface_name)
        surface_data = self.model.get_layer_surface_data(biome_name, layer_name, surface_name)
        self._set_layer_surface_subtractive(biome_name, layer_name, surface_data)

    def get_biome_surface_falloff(self, biome_name, surface_name):
        return self.model.get_biome_surface_falloff(biome_name, surface_name)

    def get_biome_surface_falloff_radius(self, biome_name, surface_name):
        return self.model.get_biome_surface_falloff_radius(biome_name, surface_name)

    def get_layer_surface_falloff(self, biome_name, layer_name, surface_name):
        return self.model.get_layer_surface_falloff(biome_name, layer_name, surface_name)

    def get_layer_surface_falloff_radius(self, biome_name, layer_name, surface_name):
        return self.model.get_layer_surface_falloff_radius(biome_name, layer_name, surface_name)

    def set_biome_surfaces_falloff(self, biome_name, surfaces_names, value):
        for surface_name in surfaces_names:
            self.model.set_biome_surface_falloff(biome_name, surface_name, value)
            self._set_biome_surface_falloff(biome_name, surface_name, value)

    def set_biome_surfaces_falloff_radius(self, biome_name, surfaces_names, value):
        for surface_name in surfaces_names:
            self.model.set_biome_surface_falloff_radius(biome_name, surface_name, value)
            self._set_biome_surface_falloff_radius(biome_name, surface_name, value)

    def set_layer_surfaces_falloff(self, biome_name, layer_name, surfaces_names, value):
        for surface_name in surfaces_names:
            self.model.set_layer_surface_falloff(biome_name, layer_name, surface_name, value)
            self._set_layer_surface_falloff(biome_name, layer_name, surface_name, value)

    def set_layer_surfaces_falloff_radius(self, biome_name, layer_name, surfaces_names, value):
        for surface_name in surfaces_names:
            self.model.set_layer_surface_falloff_radius(biome_name, layer_name, surface_name, value)
            self._set_layer_surface_falloff_radius(biome_name, layer_name, surface_name, value)

    def add_layer_surfaces_maya_nodes(self, biome_name, layer_name, surfaces_data):
        for surface_data in surfaces_data.values():
            self._add_layer_surface_maya_node(biome_name, layer_name, surface_data)

    def set_layer_biome_surfaces_data(self, biome_name, layer_name, surfaces_data):
        self._add_biome_surfaces_for_layer(biome_name, layer_name, surfaces_data)

    def set_layer_surfaces_data(self, biome_name, layer_name, surfaces_data):
        self._add_layer_surfaces(biome_name, layer_name, surfaces_data)

    def get_layer_surfaces_data_from_scene(self, biome_name, layer_name):
        """
        Gets the surfaces data of given layer
            biome_name: name of biome
            layer_name: name of layer
        :Returns: surfaces data
        :rtype: dict
        """
        additive_surfaces = self._get_layer_additive_surfaces(biome_name, layer_name)
        subtractive_surfaces = self._get_layer_subtractive_surfaces(biome_name, layer_name)

        surfaces_data = self.model.get_default_surfaces_data()
        for additive_surface in additive_surfaces or []:
            surface_name = maya_utils.get_object_name_from_path(additive_surface)
            surface_data = self.model.get_default_layer_surface_data(surface_name)
            surface_data["type"] = "additive"
            surface_data["path"] = additive_surface
            surfaces_data[surface_name] = surface_data

        for subtractive_surface in subtractive_surfaces or []:
            surface_name = maya_utils.get_object_name_from_path(subtractive_surface)
            surface_data = self.model.get_default_layer_surface_data(surface_name)
            surface_data["type"] = "subtractive"
            surface_data["path"] = subtractive_surface
            surfaces_data[surface_name] = surface_data

        return surfaces_data

    def add_biome_surfaces_maya_nodes(self, biome_name, surfaces_data):
        for surface_data in surfaces_data.values():
            self._add_biome_surface_maya_node(biome_name, surface_data)

    def _add_biome_surface_maya_node(self, biome_name, surface_data):
        biome_surfaces_group_path = self._get_biome_surfaces_group_path(biome_name)
        surface_name = surface_data["name"]

        cmds.group(name=surface_name, em=True, parent=biome_surfaces_group_path)
        surface_path = self._get_biome_surface_path(biome_name, surface_name)
        self._add_surface_attributes(surface_path)
        self._set_surface_attributes(surface_path, surface_data)

    def _add_layer_surface_maya_node(self, biome_name, layer_name, surface_data):
        layer_surfaces_group_path = self._get_layer_surfaces_group_path(biome_name, layer_name)
        surface_name = surface_data["name"]

        cmds.group(name=surface_name, em=True, parent=layer_surfaces_group_path)
        surface_path = self._get_biome_surface_path(biome_name, surface_name)
        self._add_surface_attributes(surface_path)
        self._set_surface_attributes(surface_path, surface_data)

    def _add_biome_surface(self, biome_name, surface_data):
        surface_name = surface_data["name"]

        # Create group that represent the surface in maya
        biome_surfaces_group_path = self._get_biome_surfaces_group_path(biome_name)
        cmds.group(name=surface_name, em=True, parent=biome_surfaces_group_path)
        surface_path = self._get_biome_surface_path(biome_name, surface_name)

        # Add and set maya attributes
        self._add_surface_attributes(surface_path)
        self._set_surface_attributes(surface_path, surface_data)

    def _add_biome_surfaces(self, biome_name, surfaces_data):
        for layer_path in biomes_utils.get_layers_transforms_paths_for_biome(biome_name):
            layer_name = biomes_utils.get_layer_name_from_transform_path(biome_name, layer_path)
            for surface_data in surfaces_data.values():
                self._add_biome_surface(biome_name, surface_data)
                self._add_biome_surface_for_layer(biome_name, layer_name, surface_data)

    def _add_biome_surfaces_for_layer(self, biome_name, layer_name, surfaces_data):
        for surface_data in surfaces_data.values():
            self._add_biome_surface_for_layer(biome_name, layer_name, surface_data)

    def _add_biome_surface_for_layer(self, biome_name, layer_name, surface_data):

        surface_name = surface_data["name"]
        surface_type = surface_data["type"]

        instantiate_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)

        # Add bifrost surface subtractive node
        subtract_surface_node_name = self._get_biome_subtractive_surface_node_name(surface_name)

        bifrost_utils.add_subtract_surface(
            instantiate_graph_path,
            subtract_surface_node_name
        )

        self._add_biome_surface_bifrost_input_node(biome_name, layer_name, surface_data)

        if surface_type == "additive":
            self._set_biome_bifrost_surface_additive(biome_name, layer_name, surface_name)
        else:
            self._set_biome_bifrost_surface_subtractive(biome_name, layer_name, surface_name)

    def _add_layer_surfaces(self, biome_name, layer_name, surfaces_data):
        for surface_data in surfaces_data.values():
            self._add_layer_surface(biome_name, layer_name, surface_data)

    def _add_layer_surface(self, biome_name, layer_name, surface_data):
        surface_name = surface_data["name"]
        surface_type = surface_data["type"]
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)

        # Create group that represent the surface in maya
        layer_surfaces_group_path = self._get_layer_surfaces_group_path(biome_name, layer_name)
        cmds.group(name=surface_name, em=True, parent=layer_surfaces_group_path)
        surface_path = self._get_layer_surface_path(biome_name, layer_name, surface_name)

        # Add and set maya attributes
        self._add_surface_attributes(surface_path)
        self._set_surface_attributes(surface_path, surface_data)

        # Add bifrost surface input node
        self._add_layer_surface_bifrost_input_node(biome_name, layer_name, surface_data)

        # Add bifrost surface subtractive node
        subtract_surface_node_name = self._get_layer_subtractive_surface_node_name(surface_name)
        bifrost_utils.add_subtract_surface(
            layer_graph_path,
            subtract_surface_node_name
        )

        if surface_type == "additive":
            self._set_layer_bifrost_surface_additive(biome_name, layer_name, surface_name)
        else:
            self._set_layer_bifrost_surface_subtractive(biome_name, layer_name, surface_name)

    def _add_biome_surface_bifrost_input_node(self, biome_name, layer_name, surface_data):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        instantiate_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)

        surface_name = surface_data["name"]
        surface_mesh_path = surface_data["path"]
        input_node_name = self._get_biome_surface_input_node_name(surface_name)

        for graph_path in [scatter_graph_path, instantiate_graph_path]:
            bifrost_utils.add_input_node(graph_path, input_node_name)
            bifrost_utils.add_input_path(graph_path, input_node_name, surface_mesh_path, port_name=surface_name)

    def _add_layer_surface_bifrost_input_node(self, biome_name, layer_name, surface_data):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        instantiate_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)

        surface_name = surface_data["name"]
        surface_mesh_path = surface_data["path"]
        input_node_name = self._get_layer_surface_input_node_name(surface_name)

        for graph_path in [scatter_graph_path, instantiate_graph_path]:
            bifrost_utils.add_input_node(graph_path, input_node_name)
            bifrost_utils.add_input_path(graph_path, input_node_name, surface_mesh_path, port_name=surface_name)

    def _set_biome_bifrost_surface_additive(self, biome_name, layer_name, surface_name):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        instantiate_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        surface_input_name = self._get_biome_surface_input_node_name(surface_name)
        bifrost_utils.disconnect_port(instantiate_graph_path, surface_input_name, surface_name)
        bifrost_utils.connect_nodes(
            scatter_graph_path,
            surface_input_name,
            nomenclature.ADDITIVE_SURFACES_ARRAY_NODE_NAME
        )

    def _set_biome_bifrost_surface_subtractive(self, biome_name, layer_name, surface_name):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        instantiate_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)

        surface_input_name = self._get_biome_surface_input_node_name(surface_name)
        bifrost_utils.disconnect_port(scatter_graph_path, surface_input_name, surface_name)
        subtract_node_name = self._get_biome_subtractive_surface_node_name(surface_name)
        self._set_bifrost_surface_subtractive(
            instantiate_graph_path,
            surface_input_name,
            subtract_node_name,
            surface_name
        )

    def _set_layer_bifrost_surface_additive(self, biome_name, layer_name, surface_name):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)

        surface_input_name = self._get_layer_surface_input_node_name(surface_name)
        surface_data = self.model.get_layer_surface_data(biome_name, layer_name, surface_name)
        self._disconnect_bifrost_subtractive_surface_node(biome_name, layer_name, surface_data)

        bifrost_utils.connect_nodes(
            scatter_graph_path,
            surface_input_name,
            nomenclature.ADDITIVE_SURFACES_ARRAY_NODE_NAME
        )

    def _set_layer_bifrost_surface_subtractive(self, biome_name, layer_name, surface_name):
        instantiate_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        surface_input_name = self._get_layer_surface_input_node_name(surface_name)
        bifrost_utils.disconnect_port(instantiate_graph_path, surface_input_name, surface_name)
        subtract_node_name = self._get_layer_subtractive_surface_node_name(surface_name)
        self._set_bifrost_surface_subtractive(instantiate_graph_path, surface_input_name, subtract_node_name, surface_name)

    @staticmethod
    def _set_bifrost_surface_subtractive(layer_graph_path, surface_input_name, subtract_node_name, surface_name):

        bifrost_utils.connect_ports(
            layer_graph_path,
            "/surface_instances.output",
            "/{}.instances".format(subtract_node_name)
        )

        bifrost_utils.connect_ports(
            layer_graph_path,
            "/{}.{}".format(surface_input_name, surface_name),
            "/{}.geometry".format(subtract_node_name)
        )
        bifrost_utils.connect_ports(
            layer_graph_path,
            "/{}.delete_indices".format(subtract_node_name),
            "/point_indices_to_remove.{}_remove".format(surface_name)
        )

        bifrost_utils.connect_ports(
            layer_graph_path,
            "/{}.scale_values".format(subtract_node_name),
            "/multiply_surfaces_scale_falloff.{}_scales".format(surface_name)
        )

    @staticmethod
    def _get_biome_surface_input_node_name(surface_name):
        return "BIOME_{}_input".format(surface_name)

    @staticmethod
    def _get_layer_surface_input_node_name(surface_name):
        return "LAYER_{}_input".format(surface_name)

    @staticmethod
    def _get_surface_types_dict():
        return {
            "additive": 0,
            "subtractive": 1
        }

    @staticmethod
    def _add_surface_attributes(surface_path):
        cmds.addAttr(
            surface_path,
            ln=nomenclature.SURFACE_MESH_PATH_ATTRIBUTE_NAME,
            at="message")

        cmds.addAttr(
            surface_path,
            ln="type",
            at="enum",
            en="additive:subtractive",
            k=True
        )

    def _set_surface_attributes(self, surface_path, surface_data):
        surface_mesh_path = surface_data["path"]
        surface_type = surface_data["type"]
        self._set_surface_mesh_path_attribute(surface_path, surface_mesh_path)
        self._set_surface_type_attribute(surface_path, surface_type)

    @staticmethod
    def _set_surface_mesh_path_attribute(surface_path, mesh_path):
        cmds.connectAttr("{}.message".format(mesh_path),
                         "{}.{}".format(surface_path, nomenclature.SURFACE_MESH_PATH_ATTRIBUTE_NAME), force=True)

    def _set_surface_type_attribute(self, surface_path, surface_type):
        cmds.setAttr("{}.type".format(surface_path), self._get_surface_types_dict()[surface_type])

    @staticmethod
    def _setup_subtractive_surface(graph_path, surface_name, surface_mesh_path, surface_input_name):

        bifrost_utils.add_input_node(graph_path, surface_input_name)

        subtract_surface_node = bifrost_utils.add_subtract_surface(
            graph_path,
            "{}_subtract_surface".format(surface_name)
        )

        bifrost_utils.add_input_path(
            graph_path,
            surface_input_name,
            surface_mesh_path,
            port_name=surface_name
        )

        bifrost_utils.connect_ports(
            graph_path,
            "/surface_instances.output",
            "/{}.instances".format(subtract_surface_node)
        )

        bifrost_utils.connect_ports(
            graph_path,
            "/{}.{}".format(surface_input_name, surface_name),
            "/{}.geometry".format(subtract_surface_node)
        )
        bifrost_utils.connect_ports(
            graph_path,
            "/{}.delete_indices".format(subtract_surface_node),
            "/point_indices_to_remove.{}_remove".format(surface_name)
        )

        bifrost_utils.connect_ports(
            graph_path,
            "/{}.scale_values".format(subtract_surface_node),
            "/multiply_surfaces_scale_falloff.{}_scales".format(surface_name)
        )

    def _set_biome_surface_additive(self, biome_name, surface_data):
        surface_name = surface_data["name"]

        surface_path = self._get_biome_surface_path(biome_name, surface_name)
        self._set_surface_type_attribute(surface_path, "additive")

        for layer_transform_path in biomes_utils.get_layers_transforms_paths_for_biome(biome_name):
            layer_name = biomes_utils.get_layer_name_from_transform_path(biome_name, layer_transform_path)
            self._disconnect_bifrost_subtractive_surface_node(biome_name, layer_name, surface_data)
            self._set_biome_bifrost_surface_additive(biome_name, layer_name, surface_name)

    def _set_biome_surface_subtractive(self, biome_name, surface_data):
        surface_name = surface_data["name"]
        surface_path = self._get_biome_surface_path(biome_name, surface_name)
        self._set_surface_type_attribute(surface_path, "subtractive")

        for layer_transform_path in biomes_utils.get_layers_transforms_paths_for_biome(biome_name):
            layer_name = biomes_utils.get_layer_name_from_transform_path(biome_name, layer_transform_path)
            self._set_biome_bifrost_surface_subtractive(biome_name, layer_name, surface_name)

    def _set_layer_surface_additive(self, biome_name, layer_name, surface_data):
        surface_path = self._get_layer_surface_path(biome_name, layer_name, surface_data["name"])
        self._set_surface_type_attribute(surface_path, "additive")
        self._set_layer_bifrost_surface_additive(biome_name, layer_name, surface_data["name"])

    def _set_layer_surface_subtractive(self, biome_name, layer_name, surface_data):
        surface_path = self._get_layer_surface_path(biome_name, layer_name, surface_data["name"])
        self._set_surface_type_attribute(surface_path, "subtractive")
        self._set_layer_bifrost_surface_subtractive(biome_name, layer_name, surface_data["name"])

    def _set_biome_surface_falloff(self, biome_name, surface_name, value):
        subtract_surface_node = self._get_biome_subtractive_surface_node_name(surface_name)
        for layer_name in self.biomes_controller.get_layers_names_for_biome(biome_name):
            instantiate_graph_shape_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
            bifrost_utils.set_port_value(
                instantiate_graph_shape_path,
                "/" + subtract_surface_node + "/scale_falloff_on_off",
                "condition",
                math_utils.bool_to_string(value)
            )

    def _set_biome_surface_falloff_radius(self, biome_name, surface_name, value):
        subtract_surface_node = self._get_biome_subtractive_surface_node_name(surface_name)
        for layer_graph_path in biomes_utils.get_layers_instantiate_graphs_paths_for_biome(biome_name):
            bifrost_utils.set_port_value(
                layer_graph_path,
                "/" + subtract_surface_node + "/falloff_radius",
                "from_end",
                value
            )

    def _set_layer_surface_falloff(self, biome_name, layer_name, surface_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        subtract_surface_node = self._get_layer_subtractive_surface_node_name(surface_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            "/" + subtract_surface_node + "/scale_falloff_on_off",
            "condition",
            math_utils.bool_to_string(value)
        )

    def _set_layer_surface_falloff_radius(self, biome_name, layer_name, surface_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        subtract_surface_node = self._get_layer_subtractive_surface_node_name(surface_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            "/" + subtract_surface_node + "/falloff_radius",
            "from_end",
            value
        )

    def _remove_biome_surfaces(self, biome_name, surfaces_data):
        for surface_data in surfaces_data:
            self._remove_biome_surface(biome_name, surface_data)

    def _remove_biome_surface(self, biome_name, surface_data):
        surface_name = surface_data["name"]
        surface_path = self._get_biome_surface_path(biome_name, surface_name)
        cmds.delete([surface_path])
        for layer_transform_path in biomes_utils.get_layers_transforms_paths_for_biome(biome_name):
            layer_name = biomes_utils.get_layer_name_from_transform_path(biome_name, layer_transform_path)
            self._remove_biome_surface_input_node(biome_name, layer_name, surface_name)
            self._remove_biome_surface_subtractive_node(biome_name, layer_name, surface_name)

    def _remove_layer_surfaces(self, biome_name, layer_name, surfaces_data):
        for surface_data in surfaces_data:
            self._remove_layer_surface(biome_name, layer_name, surface_data)

    def _remove_layer_surface(self, biome_name, layer_name, surface_data):
        surface_name = surface_data["name"]
        surface_path = self._get_layer_surface_path(biome_name, layer_name, surface_name)
        cmds.delete([surface_path])
        self._remove_layer_surface_input_node(biome_name, layer_name, surface_name)
        self._remove_layer_surface_subtractive_node(biome_name, layer_name, surface_name)

    def _remove_biome_surface_input_node(self, biome_name, layer_name, surface_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        surface_input_node = self._get_biome_surface_input_node_name(surface_name)
        bifrost_utils.remove_node(layer_graph_path, surface_input_node)

    def _remove_biome_surface_subtractive_node(self, biome_name, layer_name, surface_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        subtract_surface_node = self._get_biome_subtractive_surface_node_name(surface_name)
        bifrost_utils.remove_node(layer_graph_path, subtract_surface_node)

    def _remove_layer_surface_input_node(self, biome_name, layer_name, surface_name):
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        surface_input_node = self._get_layer_surface_input_node_name(surface_name)
        bifrost_utils.remove_node(scatter_graph_path, surface_input_node)

    def _remove_layer_surface_subtractive_node(self, biome_name, layer_name, surface_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        subtract_surface_node = self._get_layer_subtractive_surface_node_name(surface_name)
        bifrost_utils.remove_node(layer_graph_path, subtract_surface_node)

    def _disconnect_bifrost_subtractive_surface_node(self, biome_name, layer_name, surface_data):
        """
        Disconnects a subtractive surface, based on the surface_data it's given.
        If the "parent" value of the surface data is "biome",
        will disconnect a biome surface based on the name of the surface,
        else disconnects a layer surface based on the name of the surface
        """
        surface_name = surface_data["name"]
        surface_parent = surface_data["parent"]
        if surface_parent == "biome":
            subtract_node_name = self._get_biome_subtractive_surface_node_name(surface_name)
        else:
            subtract_node_name = self._get_layer_subtractive_surface_node_name(surface_name)

        instantiate_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)

        bifrost_utils.disconnect_port(instantiate_graph_path, subtract_node_name, "delete_indices")
        bifrost_utils.disconnect_port(instantiate_graph_path, subtract_node_name, "scale_values")

    def _get_layer_subtractive_surface_node_name(self, surface_name):
        return "LAYER_{}".format(self._get_subtractive_surface_node_name(surface_name))

    def _get_biome_subtractive_surface_node_name(self, surface_name):
        return "BIOME_{}".format(self._get_subtractive_surface_node_name(surface_name))

    @staticmethod
    def _get_subtractive_surface_node_name(surface_name):
        return "{}_subtractive_surface".format(surface_name)

    @staticmethod
    def _set_biome_surfaces(
            biome_name,
            surfaces,
            surfaces_inputs_node_name,
            surfaces_array_node_name,
            surfaces_port_name
    ):
        for layer_graph_path in biomes_utils.get_layers_graphs_paths_for_biome(biome_name):
            surfaces_str = " ".join(surfaces)
            try:
                bifrost_utils.remove_compound_port(layer_graph_path, surfaces_port_name)
            except RuntimeError:
                # Port does not exist (the case when the biome has no surfaces)
                pass
            if not surfaces:
                return

            bifrost_utils.add_output_port(
                layer_graph_path,
                surfaces_inputs_node_name,
                surfaces_port_name,
                default_value=surfaces_str
            )

            source_port = "{}.{}".format(
                surfaces_inputs_node_name,
                surfaces_port_name
            )
            destination_port = "{}.{}".format(
                surfaces_array_node_name,
                surfaces_port_name
            )
            bifrost_utils.connect_ports(layer_graph_path, source_port, destination_port)

    def _set_biome_additive_surfaces(self, biome_name, surfaces):
        self._set_biome_surfaces(
            biome_name,
            surfaces,
            "/" + nomenclature.ADDITIVE_SURFACES_INPUTS_NODE_NAME,
            "/" + nomenclature.ADDITIVE_SURFACES_ARRAY_NODE_NAME,
            nomenclature.BIOME_ADDITIVE_SURFACES_PORT_NAME
        )

    def _set_biome_subtractive_surfaces(self, biome_name, surfaces):
        self._set_biome_surfaces(
            biome_name,
            surfaces,
            "/" + nomenclature.SUBTRACTIVE_SURFACES_INPUTS_NODE_NAME,
            "/" + nomenclature.SUBTRACTIVE_SURFACES_ARRAY_NODE_NAME,
            nomenclature.BIOME_SUBTRACTIVE_SURFACES_PORT_NAME
        )

    def _set_biome_additive_surfaces_for_layer(self, biome_name, layer_name, surfaces):
        self._set_layer_surfaces(
            biome_name,
            layer_name,
            surfaces,
            "/" + nomenclature.ADDITIVE_SURFACES_INPUTS_NODE_NAME,
            "/" + nomenclature.ADDITIVE_SURFACES_ARRAY_NODE_NAME,
            nomenclature.BIOME_ADDITIVE_SURFACES_PORT_NAME
        )

    @staticmethod
    def _set_layer_surfaces(
            biome_name,
            layer_name,
            surfaces,
            surfaces_inputs_node_name,
            surfaces_array_node_name,
            surfaces_port_name
    ):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        surfaces_str = " ".join(surfaces)
        try:
            bifrost_utils.remove_compound_port(layer_graph_path, surfaces_port_name)
        except RuntimeError:
            # Port does not exist (the case when the layer has no surfaces)
            pass
        bifrost_utils.add_output_port(
            layer_graph_path,
            surfaces_inputs_node_name,
            surfaces_port_name,
            default_value=surfaces_str
        )
        if not surfaces:
            return

        source_port = "{}.{}".format(
            surfaces_inputs_node_name,
            surfaces_port_name
        )
        destination_port = "{}.{}".format(
            surfaces_array_node_name,
            surfaces_port_name
        )
        bifrost_utils.connect_ports(layer_graph_path, source_port, destination_port)

    @staticmethod
    def _get_biome_surfaces_group_path(biome_name):
        biome_transform_path = biomes_utils.get_biome_transform_path(biome_name)
        return "|".join((biome_transform_path, nomenclature.SURFACES_GROUP_NAME))

    @staticmethod
    def _get_layer_surfaces_group_path(biome_name, layer_name):
        layer_transform_path = biomes_utils.get_layer_group_path(biome_name, layer_name)
        return "|".join((layer_transform_path, nomenclature.SURFACES_GROUP_NAME))

    def _get_biome_surface_path(self, biome_name, surface_name):
        biome_surfaces_group_path = self._get_biome_surfaces_group_path(biome_name)
        return "|".join((biome_surfaces_group_path, surface_name))

    def _get_layer_surface_path(self, biome_name, layer_name, surface_name):
        layer_surfaces_group_path = self._get_layer_surfaces_group_path(biome_name, layer_name)
        return "|".join((layer_surfaces_group_path, surface_name))

    def _get_biome_surfaces_paths(self, biome_name):
        biome_surfaces_group_path = self._get_biome_surfaces_group_path(biome_name)
        if not cmds.objExists(biome_surfaces_group_path):
            return []
        return cmds.listRelatives(biome_surfaces_group_path, c=True, f=True, type="transform")

    def _get_layer_surfaces_paths(self, biome_name, layer_name):
        layer_surfaces_group_path = self._get_layer_surfaces_group_path(biome_name, layer_name)
        if not cmds.objExists(layer_surfaces_group_path):
            return []
        return cmds.listRelatives(layer_surfaces_group_path, c=True, f=True, type="transform")

    def _get_biome_additive_surfaces(self, biome_name):
        biome_surfaces_paths = self._get_biome_surfaces_paths(biome_name)
        if not biome_surfaces_paths:
            return
        return [
            biome_surface_path for biome_surface_path in biome_surfaces_paths
            if self._get_biome_surface_type(
                biome_name,
                maya_utils.get_object_name_from_path(biome_surface_path)
            ) == "additive"
        ]

    def _get_biome_subtractive_surfaces(self, biome_name):
        biome_surfaces_paths = self._get_biome_surfaces_paths(biome_name)
        if not biome_surfaces_paths:
            return
        return [
            biome_surface_path for biome_surface_path in biome_surfaces_paths
            if self._get_biome_surface_type(
                biome_name,
                maya_utils.get_object_name_from_path(biome_surface_path)
            ) == "subtractive"
        ]

    def _get_biome_surface_type(self, biome_name, surface_name):
        biome_surface_path = self._get_biome_surface_path(biome_name, surface_name)
        return cmds.getAttr(
            "{}.{}".format(biome_surface_path, nomenclature.SURFACE_TYPE_ATTRIBUTE_NAME),
            asString=True
        )

    def _get_layer_surface_type(self, biome_name, layer_name, surface_name):
        layer_surface_path = self._get_layer_surface_path(biome_name, layer_name, surface_name)
        return cmds.getAttr(
            "{}.{}".format(layer_surface_path, nomenclature.SURFACE_TYPE_ATTRIBUTE_NAME),
            asString=True
        )

    def _get_surface_mesh_path(self, surface_path):
        return maya_utils.get_connected_object_from_message(surface_path, nomenclature.SURFACE_MESH_PATH_ATTRIBUTE_NAME)

    def _get_layer_surfaces(self, biome_name, layer_name):
        return self._get_layer_additive_surfaces(biome_name, layer_name) + \
            self._get_layer_subtractive_surfaces(biome_name, layer_name)

    def _get_layer_additive_surfaces(self, biome_name, layer_name):
        layer_surfaces_paths = self._get_layer_surfaces_paths(biome_name, layer_name)
        if not layer_surfaces_paths:
            return
        return [
            layer_surface_path for layer_surface_path in layer_surfaces_paths
            if self._get_layer_surface_type(
                biome_name,
                layer_name,
                maya_utils.get_object_name_from_path(layer_surface_path)
            ) == "additive"
        ]

    def _get_layer_subtractive_surfaces(self, biome_name, layer_name):
        layer_surfaces_paths = self._get_layer_surfaces_paths(biome_name, layer_name)
        if not layer_surfaces_paths:
            return
        return [
            layer_surface_path for layer_surface_path in layer_surfaces_paths
            if self._get_layer_surface_type(
                biome_name,
                layer_name,
                maya_utils.get_object_name_from_path(layer_surface_path)
            ) == "subtractive"
        ]

    def _get_biome_surfaces_data(self, biome_name):
        """
        Gets the surfaces data of given biome
            biome_name: name of biome
        :Returns: surfaces data
        :rtype: dict
        """
        biome_surfaces_paths = self._get_biome_surfaces_paths(biome_name)
        biome_surfaces_data = self.model.get_default_surfaces_data()
        for surface_path in biome_surfaces_paths or []:
            surface_name = maya_utils.get_object_name_from_path(surface_path)
            surface_data = self.model.get_default_biome_surface_data(surface_name)
            surface_data["path"] = self._get_surface_mesh_path(surface_path)
            surface_data["type"] = self._get_biome_surface_type(biome_name, surface_name)
            biome_surfaces_data[surface_data["name"]] = surface_data

        return biome_surfaces_data

