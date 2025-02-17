import maya.cmds as cmds
from .utils import bifrost_utils, biomes_utils, maya_utils
from biomes.utils import nomenclature, math_utils


class AssetsController:

    def __init__(self, biomes_controller, model):
        self.biomes_controller = biomes_controller
        self.model = model
        self.copied_assets = []  # List of copied assets data

    def add_asset(self, biome_name, layer_name, asset_name, asset_data=None):
        asset_data = self.model.add_asset(biome_name, layer_name, asset_name, asset_data)
        if not asset_data["meshes"]:
            meshes = maya_utils.get_selected_meshes()
            meshes_transforms = [cmds.listRelatives(mesh, p=True, f=True)[0] for mesh in meshes]
            asset_data["meshes"] = meshes_transforms

        # Pause graph to avoid computation while creating nodes
        paused = self.biomes_controller.pause_graphs_for_layer(biome_name, layer_name)

        self._add_asset(biome_name, layer_name, asset_data)

        if not paused:
            # Set back graph computation
            self.biomes_controller.unpause_graphs_for_layer(biome_name, layer_name)

        return asset_data

    def add_multi_assets(self, biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        # Pause graph to avoid computation while creating nodes
        paused = biomes_utils.pause_graphs_for_layer(biome_name, layer_name)
        for mesh in maya_utils.get_selected_meshes():
            transform = cmds.listRelatives(mesh, p=True, f=True)[0]
            asset_name = maya_utils.get_object_name_from_path(transform)
            asset_data = self.model.add_asset(biome_name, layer_name, asset_name)
            asset_data["meshes"] = [transform]
            self._add_asset(biome_name, layer_name, asset_data)
        # Set back graph computation
        if not paused:
            biomes_utils.unpause_graphs_for_layer(biome_name, layer_name)

    def add_asset_meshes(self, biome_name, layer_name, asset_name):
        meshes = maya_utils.get_selected_meshes()
        transforms = [cmds.listRelatives(mesh, p=True, f=True)[0] for mesh in meshes]
        for transform_path in transforms:
            self.model.add_asset_mesh(biome_name, layer_name, asset_name, transform_path)

        self._add_asset_meshes(biome_name, layer_name, asset_name, meshes)

    def remove_asset_meshes(self, biome_name, layer_name, asset_name, meshes_names):
        for mesh_name in meshes_names:
            self.model.remove_asset_mesh(biome_name, layer_name, asset_name, mesh_name)
        self._remove_asset_meshes(biome_name, layer_name, asset_name, meshes_names)

    def get_copied_assets(self):
        return self.copied_assets

    @staticmethod
    def get_selected_meshes():
        return maya_utils.get_selected_meshes()

    def copy_assets(self, biome_name, layer_name, assets_names):
        self.copied_assets = [self.get_asset_data(biome_name, layer_name, asset_name).copy()
                              for asset_name in assets_names]

    def paste_assets(self, biome_name, layer_name):
        pasted_assets_data = []
        for asset_data in self.copied_assets:
            copied_asset_data = asset_data.copy()
            pasted_asset_data = self.add_asset(biome_name, layer_name, copied_asset_data["name"], copied_asset_data)
            pasted_assets_data.append(pasted_asset_data)
        return pasted_assets_data

    def duplicate_asset(self, biome_name, layer_name, asset_name):
        asset_data = self.model.duplicate_asset(biome_name, layer_name, asset_name)
        self._add_asset(biome_name, layer_name, asset_data)

        return asset_data

    def remove_assets(self, biome_name, layer_name, asset_names):
        for asset_name in asset_names:
            self.remove_asset(biome_name, layer_name, asset_name)

    def remove_asset(self, biome_name, layer_name, asset_name):
        self.model.remove_asset(biome_name, layer_name, asset_name)
        self._remove_asset(biome_name, layer_name, asset_name)

    def set_asset_visibility(self, biome_name, layer_name, asset_name, visibility):
        self.model.set_asset_visibility(biome_name, layer_name, asset_name, visibility)
        self._set_asset_visibility(biome_name, layer_name, asset_name, visibility)

    @staticmethod
    def assert_selection_for_asset_creation():
        if not maya_utils.get_selected_meshes():
            return "Select at least one mesh first"

    def rename_asset(self, biome_name, layer_name, asset_name, new_asset_name):
        """
        Renames the given asset
        Fix the name for maya if it contains invalid characters
        Also checks with the model if nothing is clashing, if so makes it unique
            biome_name: name of layer's biome
            layer_name: name of asset's layer
            asset_name: name of asset to rename
            new_asset_name: new name for the asset
        :Returns: new asset name
        :rtype: str
        """
        new_asset_data = self.model.rename_asset(biome_name, layer_name, asset_name, new_asset_name)
        new_asset_name = new_asset_data["name"]
        self._rename_asset(biome_name, layer_name, asset_name, new_asset_name)
        return new_asset_name

    def get_asset_meshes(self, biome_name, layer_name, asset_name):
        return self.model.get_asset_meshes(biome_name, layer_name, asset_name)

    def get_asset_display(self, biome_name, layer_name, asset_name):
        return self.model.get_asset_display(biome_name, layer_name, asset_name)

    @staticmethod
    def get_default_asset_name():
        selected = cmds.ls(sl=True)
        if not selected:
            return nomenclature.DEFAULT_ASSET_NAME
        else:
            return maya_utils.get_object_name_from_path(selected[0])

    def get_asset_data(self, biome_name, layer_name, asset_name):
        return self.model.get_asset_data(biome_name, layer_name, asset_name)

    def get_assets_data(self, biome_name, layer_name):
        return self.model.get_assets_data(biome_name, layer_name)

    def get_asset_arnold_data(self, biome_name, layer_name, asset_name):
        return self.model.get_asset_arnold_data(biome_name, layer_name, asset_name)

    def set_assets_probability(self, biome_name, layer_name, asset_names, value):
        for asset_name in asset_names:
            self.set_asset_probability(biome_name, layer_name, asset_name, value)

    def set_asset_probability(self, biome_name, layer_name, asset_name, value):
        self.model.set_asset_probability(biome_name, layer_name, asset_name, value)
        self._set_asset_probability(biome_name, layer_name, asset_name, value)

    def set_asset_display(self, biome_name, layer_name, asset_name, value):
        self.model.set_asset_display(biome_name, layer_name, asset_name, value)
        self._set_asset_display(biome_name, layer_name, asset_name, value)

    def set_subdiv_type(self, biome_name, layer_name, asset_names, value):
        for asset_name in asset_names:
            self.model.set_subdiv_type(biome_name, layer_name, asset_name, value)
            self._set_subdiv_type(biome_name, layer_name, asset_name, value)

    def set_subdiv_iterations(self, biome_name, layer_name, asset_names, value):
        for asset_name in asset_names:
            self.model.set_subdiv_iterations(biome_name, layer_name, asset_name, value)
            self._set_subdiv_iterations(biome_name, layer_name, asset_name, value)

    def set_subdiv_adaptive_error(self, biome_name, layer_name, asset_names, value):
        for asset_name in asset_names:
            self.model.set_subdiv_adaptive_error(biome_name, layer_name, asset_name, value)
            self._set_subdiv_adaptive_error(biome_name, layer_name, asset_name, value)

    def set_subdiv_adaptive_metric(self, biome_name, layer_name, asset_names, value):
        for asset_name in asset_names:
            self.model.set_subdiv_adaptive_metric(biome_name, layer_name, asset_name, value)
            self._set_subdiv_adaptive_metric(biome_name, layer_name, asset_name, value)

    def set_subdiv_adaptive_space(self, biome_name, layer_name, asset_names, value):
        for asset_name in asset_names:
            self.model.set_subdiv_adaptive_space(biome_name, layer_name, asset_name, value)
            self._set_subdiv_adaptive_space(biome_name, layer_name, asset_name, value)

    def set_subdiv_frustum_ignore(self, biome_name, layer_name, asset_names, value):
        for asset_name in asset_names:
            self.model.set_subdiv_frustum_ignore(biome_name, layer_name, asset_name, value)
            self._set_subdiv_frustum_ignore(biome_name, layer_name, asset_name, value)

    def set_subdiv_uv_smoothing(self, biome_name, layer_name, asset_names, value):
        for asset_name in asset_names:
            self.model.set_subdiv_uv_smoothing(biome_name, layer_name, asset_name, value)
            self._set_subdiv_uv_smoothing(biome_name, layer_name, asset_name, value)

    def set_subdiv_smooth_derivs(self, biome_name, layer_name, asset_names, value):
        for asset_name in asset_names:
            self.model.set_subdiv_smooth_derivs(biome_name, layer_name, asset_name, value)
            self._set_subdiv_smooth_derivs(biome_name, layer_name, asset_name, value)

    def set_displacement_padding(self, biome_name, layer_name, asset_names, value):
        for asset_name in asset_names:
            self.model.set_displacement_padding(biome_name, layer_name, asset_name, value)
            self._set_displacement_padding(biome_name, layer_name, asset_name, value)

    def set_displacement_height(self, biome_name, layer_name, asset_names, value):
        for asset_name in asset_names:
            self.model.set_displacement_height(biome_name, layer_name, asset_name, value)
            self._set_displacement_height(biome_name, layer_name, asset_name, value)

    def set_displacement_zero_value(self, biome_name, layer_name, asset_names, value):
        for asset_name in asset_names:
            self.model.set_displacement_zero_value(biome_name, layer_name, asset_name, value)
            self._set_displacement_zero_value(biome_name, layer_name, asset_name, value)

    def set_displacement_autobump(self, biome_name, layer_name, asset_names, value):
        for asset_name in asset_names:
            self.model.set_displacement_autobump(biome_name, layer_name, asset_name, value)
            self._set_displacement_autobump(biome_name, layer_name, asset_name, value)

    def set_displacement_visibility(self, biome_name, layer_name, asset_names, value):
        for asset_name in asset_names:
            self.model.set_displacement_autobump_visibility(biome_name, layer_name, asset_name, value)
            self._set_displacement_visibility(biome_name, layer_name, asset_name, value)

    def set_normals_smoothing(self, biome_name, layer_name, asset_names, value):
        for asset_name in asset_names:
            self.model.set_normals_smoothing(biome_name, layer_name, asset_name, value)
            self._set_normals_smoothing(biome_name, layer_name, asset_name, value)

    def set_layer_assets_data(self, biome_name, layer_name, assets_data):
        for asset_name, asset_data in assets_data.items():
            self._add_asset(biome_name, layer_name, asset_data)

    def get_assets_data_from_scene(self, biome_name, layer_name):
        """
        Gets the assets data from the given layer
        Args:
            biome_name (str): name of biome
            layer_name (str): name of layer
        Returns:
            (dict): assets data of the layer
        """
        assets_group_path = biomes_utils.get_assets_group_path(biome_name, layer_name)
        assets_data = dict()
        if not cmds.objExists(assets_group_path):
            return assets_data
        for asset_name in cmds.listRelatives(assets_group_path, c=True) or []:
            asset_data = self.model.get_default_asset_data(asset_name)
            asset_data["visible"] = self._get_asset_visibility(biome_name, layer_name, asset_name)
            asset_data["probability"] = self._get_asset_probability(biome_name, layer_name, asset_name)
            asset_data["display"] = self._get_asset_display(biome_name, layer_name, asset_name)
            asset_data["meshes"] = self._get_asset_meshes(biome_name, layer_name, asset_name)
            asset_data["arnold"] = self._get_asset_arnold_data(biome_name, layer_name, asset_name)
            assets_data[asset_name] = asset_data
        return assets_data

    def _add_asset_meshes(self, biome_name, layer_name, asset_name, meshes_paths):
        asset_node = self._get_asset_path(biome_name, layer_name, asset_name)

        for mesh_path in meshes_paths:
            message_attribute_name = maya_utils.get_next_available_message_name(asset_node)
            cmds.addAttr(
                asset_node,
                ln=message_attribute_name,
                at="message"
            )
            cmds.connectAttr("{}.message".format(mesh_path), "{}.{}".format(asset_node, message_attribute_name))
        asset_meshes = self._get_asset_meshes(biome_name, layer_name, asset_name)

        self._set_asset_meshes(biome_name, layer_name, asset_name, asset_meshes)

    def _set_asset_meshes(self, biome_name, layer_name, asset_name, meshes):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        asset_compound_name = self._get_asset_compound_name(asset_name)
        asset_inputs = self._get_asset_input_node_name(asset_name)
        input_value = " ".join(meshes)
        input_ports = bifrost_utils.list_ports(layer_graph_path, "/" + asset_inputs)
        if input_ports:
            try:
                bifrost_utils.remove_compound_port(layer_graph_path, input_ports[0].split(".")[-1])
            except RuntimeError:
                # Port does not exist (the case when the asset has no mesh)
                pass

        bifrost_utils.add_output_port(
            layer_graph_path,
            "/" + asset_inputs,
            nomenclature.INPUT_NODE_SUFFIX,
            default_value=input_value
        )
        # Check again ports, as if the value was empty, the port not created
        ports = bifrost_utils.list_ports(layer_graph_path, "/" + asset_inputs)
        if ports:
            bifrost_utils.connect_ports(
                layer_graph_path, "/" + ports[0],
                "{}.input".format("/" + asset_compound_name), create=False
            )

    def _add_asset(self, biome_name, layer_name, asset_data):
        asset_name = asset_data["name"]
        meshes = asset_data["meshes"]
        assets_group_path = biomes_utils.get_assets_group_path(biome_name, layer_name)
        if not cmds.objExists(assets_group_path):
            parent = "|".join(assets_group_path.split("|")[:-1])
            group_name = nomenclature.ASSETS_GROUP_NAME
            cmds.group(name=group_name, parent=parent, em=True)

        asset_node = cmds.group(name=asset_name, em=True, p=assets_group_path)
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)

        asset_inputs = bifrost_utils.add_input_node(
            layer_graph_path,
            name=self._get_asset_input_node_name(asset_name)
        )

        asset_compound = bifrost_utils.add_asset(
            layer_graph_path,
            self._get_asset_compound_name(asset_name)
        )
        self._add_asset_meshes(biome_name, layer_name, asset_name, meshes)
        source_port = "/{}.geometry".format(asset_compound)
        destination_port = "{}.{}".format("/create_instances.instance_geometries", "{}_geometry".format(asset_name))
        bifrost_utils.connect_ports(layer_graph_path, source_port, destination_port)

        self._connect_asset_probability(layer_graph_path, asset_name)

        self._set_asset_data(biome_name, layer_name, asset_data)

    def _set_asset_data(self, biome_name, layer_name, asset_data):
        self._set_asset_visibility(biome_name, layer_name, asset_data["name"], asset_data["visible"])
        self._set_asset_probability(biome_name, layer_name, asset_data["name"], asset_data["probability"])

    def _get_asset_probability_index(self, graph_path, asset_name):
        probability_port = "/" + self._get_asset_probability_port(graph_path, asset_name)
        print(probability_port)
        print("OLALA")
        try:
            node, port = probability_port.split(".")
        except ValueError:
            #  For some bifrost versions compatibility
            node, instance_geometries, port = probability_port.split(".")
        return cmds.vnnNode(graph_path, node, listPortChildren="instance_geometries").index(port)

    def _add_asset_more_probabilities_node(self, graph_path, asset_name):
        """
        Adds a float array and connect it to the "more_probabilities" port of
        "randomize_selection_by_probabilities" node
        Args:
            graph_path: dag path of bifrost node
            asset_name: name of asset
        """
        more_probabilities_node = self._get_asset_more_probabilities_node_name(asset_name)
        bifrost_utils.add_node(
            graph_path,
            name=more_probabilities_node,
            node_type="BifrostGraph,Core::Constants,array<float>"
        )
        more_probabilities_port = "/" + bifrost_utils.list_ports(graph_path, "/" + more_probabilities_node)[-1]
        bifrost_utils.connect_port_to_compound(
            graph_path,
            more_probabilities_port,
            "/randomize_selection_by_probabilities.more_probabilities",
            create=False
        )

    def _connect_asset_probability(self, graph_path, asset_name):
        """
        Adds a probability node for the given asset
        Args:
            graph_path: path of the bifrost graph
            asset_name: name of the asset
        """
        asset_probability_port_path = self._get_asset_probability_port_path(asset_name)
        target_probability_index = self._get_asset_probability_index(graph_path, asset_name)
        target_probability_port = "probability_{}".format(target_probability_index)
        target_port_path = "/{}.{}".format("randomize_selection_by_probabilities", target_probability_port)
        if target_probability_index >= 8:
            # If the index is superior to 8, we are out of available ports
            # So we switch on the more_probabilities array
            if bifrost_utils.node_exists(graph_path, "more_probabilities_empty"):
                bifrost_utils.remove_node(graph_path, "more_probabilities_empty")
            bifrost_utils.add_input_port(graph_path, "/more_probabilities", target_probability_port,
                                         input_type="float")
            target_port_path = "/{}.{}".format("more_probabilities", target_probability_port)
        bifrost_utils.connect_ports(
            graph_path,
            asset_probability_port_path,
            target_port_path
        )

    def _get_asset_probability_port_path(self, asset_name):
        return "/{}.{}".format(self._get_asset_compound_name(asset_name), nomenclature.ASSET_PROBABILITY_PORT_NAME)

    def _get_asset_probability_value_port_path(self, asset_name):
        return "{}.value".format(self._get_asset_probability_node_path(asset_name))
    
    @staticmethod
    def _get_asset_more_probabilities_node_name(self, asset_name):
        return "{}_{}".format(asset_name, nomenclature.MORE_PROBABILITIES_NODE_SUFFIX)

    def _get_asset_probability_node_path(self, asset_name):
        return "/{}/{}".format(self._get_asset_compound_name(asset_name), nomenclature.PROBABILITY_NODE_NAME)

    def _get_asset_display_node_path(self, asset_name):
        return "/{}/{}".format(self._get_asset_compound_name(asset_name), nomenclature.ASSET_DISPLAY_NODE_NAME)

    def _get_asset_arnold_node_path(self, asset_name):
        return "/{}/set_Arnold_mesh_settings".format(self._get_asset_compound_name(asset_name))
    
    @staticmethod
    def _get_asset_input_node_name(asset_name):
        return "{}_{}".format(asset_name, nomenclature.INPUT_NODE_SUFFIX)
    
    @staticmethod
    def _get_asset_compound_name(asset_name):
        return "{}_{}".format(asset_name, nomenclature.COMPOUND_NODE_SUFFIX)
    
    @staticmethod
    def _get_asset_merge_node_name(asset_name):
        return "{}_{}".format(asset_name, nomenclature.MERGE_NODE_SUFFIX)
    
    @staticmethod
    def _get_asset_array_node_name(asset_name):
        return "{}_{}".format(asset_name, nomenclature.ARRAY_NODE_SUFFIX)

    def _remove_asset(self, biome_name, layer_name, asset_name):
        asset_path = self._get_asset_path(biome_name, layer_name, asset_name)
        cmds.delete(asset_path)

        # Remove related bifrost nodes
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        self._remove_bifrost_nodes_for_asset(layer_graph_path, asset_name)

    def _set_asset_visibility(self, biome_name, layer_name, asset_name, visibility):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        asset_compound = self._get_asset_compound_name(asset_name)
        asset_visibility_node = nomenclature.ASSET_VISIBILITY_NODE_NAME
        bifrost_utils.set_port_value(
            graph_path, "/{}/{}".format(asset_compound, asset_visibility_node),
            "condition", math_utils.bool_to_string(visibility)
        )

    def _set_asset_probability(self, biome_name, layer_name, asset_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        probability_node = self._get_asset_probability_node_path(asset_name)
        cmds.vnnNode(layer_graph_path, probability_node, setPortDefaultValues=(
            "value", value * self._get_probability_factor()
        ))

    def _set_asset_display(self, biome_name, layer_name, asset_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            self._get_asset_display_node_path(asset_name),
            "index",
            value
        )

    # ------------------------------
    # ARNOLD
    # ------------------------------

    def _set_subdiv_type(self, biome_name, layer_name, asset_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            "/{}/set_Arnold_mesh_settings".format(self._get_asset_compound_name(asset_name)),
            "subdiv_type",
            value
        )

    def _set_subdiv_iterations(self, biome_name, layer_name, asset_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            "/{}/set_Arnold_mesh_settings".format(self._get_asset_compound_name(asset_name)),
            "subdiv_iterations",
            int(value)
        )

    def _set_subdiv_adaptive_error(self, biome_name, layer_name, asset_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            "/{}/set_Arnold_mesh_settings".format(self._get_asset_compound_name(asset_name)),
            "subdiv_adaptive_error",
            value
        )

    def _set_subdiv_adaptive_metric(self, biome_name, layer_name, asset_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            "/{}/set_Arnold_mesh_settings".format(self._get_asset_compound_name(asset_name)),
            "subdiv_adaptive_metric",
            value
        )

    def _set_subdiv_adaptive_space(self, biome_name, layer_name, asset_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            "/{}/set_Arnold_mesh_settings".format(self._get_asset_compound_name(asset_name)),
            "subdiv_adaptive_space",
            value
        )

    def _set_subdiv_frustum_ignore(self, biome_name, layer_name, asset_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            "/{}/set_Arnold_mesh_settings".format(self._get_asset_compound_name(asset_name)),
            "subdiv_frustum_ignore",
            int(value)
        )

    def _set_subdiv_uv_smoothing(self, biome_name, layer_name, asset_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            "/{}/set_Arnold_mesh_settings".format(self._get_asset_compound_name(asset_name)),
            "subdiv_uv_smoothing",
            value
        )

    def _set_subdiv_smooth_derivs(self, biome_name, layer_name, asset_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            "/{}/set_Arnold_mesh_settings".format(self._get_asset_compound_name(asset_name)),
            "subdiv_smooth_derivs",
            int(value)
        )

    def _set_displacement_padding(self, biome_name, layer_name, asset_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            "/{}/set_Arnold_mesh_settings".format(self._get_asset_compound_name(asset_name)),
            "disp_padding",
            value
        )

    def _set_displacement_height(self, biome_name, layer_name, asset_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            "/{}/set_Arnold_mesh_settings".format(self._get_asset_compound_name(asset_name)),
            "disp_height",
            value
        )

    def _set_displacement_zero_value(self, biome_name, layer_name, asset_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            "/{}/set_Arnold_mesh_settings".format(self._get_asset_compound_name(asset_name)),
            "disp_zero_value",
            value
        )

    def _set_displacement_autobump(self, biome_name, layer_name, asset_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            "/{}/set_Arnold_mesh_settings".format(self._get_asset_compound_name(asset_name)),
            "disp_autobump",
            int(value)
        )

    def _set_displacement_visibility(self, biome_name, layer_name, asset_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            "/{}/set_Arnold_mesh_settings".format(self._get_asset_compound_name(asset_name)),
            "autobump_visibility_by_ray_type",
            value
        )

    def _set_normals_smoothing(self, biome_name, layer_name, asset_name, value):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            layer_graph_path,
            "/{}/set_Arnold_mesh_settings".format(self._get_asset_compound_name(asset_name)),
            "smoothing",
            int(value)
        )

    def _get_asset_probability_port(self, graph_path, asset_name):
        asset_compound = "/" + self._get_asset_compound_name(asset_name)
        asset_compound_port = nomenclature.ASSET_GEOMETRY_OUTPUT_NAME
        return cmds.vnnNode(graph_path, asset_compound, listConnectedNodes=True, connectedTo=asset_compound_port)[0]

    def _get_asset_meshes(self, biome_name, layer_name, asset_name):
        asset_path = self._get_asset_path(biome_name, layer_name, asset_name)
        return maya_utils.get_message_values_from_node(asset_path)

    def _rename_asset(self, biome_name, layer_name, asset_name, new_asset_name):
        asset_path = self._get_asset_path(biome_name, layer_name, asset_name)
        cmds.rename(asset_path, new_asset_name)
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)

        self._rename_bifrost_nodes_for_asset(layer_graph_path, asset_name, new_asset_name)

    def _remove_bifrost_nodes_for_asset(self, graph_path, asset_name):
        asset_compound = self._get_asset_compound_name(asset_name)
        asset_probability_node = self._get_asset_probability_node_path(asset_name)
        asset_input_node = self._get_asset_input_node_name(asset_name)

        bifrost_utils.remove_nodes(graph_path, [asset_compound, asset_probability_node, asset_input_node])

    def _rename_bifrost_nodes_for_asset(self, graph_path, asset_name, new_asset_name):
        asset_compound = self._get_asset_compound_name(asset_name)
        new_asset_compound = self._get_asset_compound_name(new_asset_name)
        asset_input_node = self._get_asset_input_node_name(asset_name)
        new_asset_input_node = self._get_asset_input_node_name(new_asset_name)

        bifrost_utils.rename_node(graph_path, asset_compound, new_asset_compound)
        bifrost_utils.rename_node(graph_path, asset_input_node, new_asset_input_node)

    def _get_asset_arnold_data(self, biome_name, layer_name, asset_name):
        arnold_data = self.model.get_default_asset_arnold_data()

        arnold_data["type"] = self._get_subdiv_type(biome_name, layer_name, asset_name)
        arnold_data["iterations"] = self._get_subdiv_iterations(biome_name, layer_name, asset_name)
        arnold_data["adaptive_error"] = self._get_subdiv_adaptive_error(biome_name, layer_name, asset_name)
        arnold_data["adaptive_metric"] = self._get_subdiv_adaptive_metric(biome_name, layer_name, asset_name)
        arnold_data["adaptive_space"] = self._get_subdiv_adaptive_space(biome_name, layer_name, asset_name)
        arnold_data["frustum_ignore"] = self._get_subdiv_frustum_ignore(biome_name, layer_name, asset_name)
        arnold_data["uv_smoothing"] = self._get_subdiv_uv_smoothing(biome_name, layer_name, asset_name)
        arnold_data["smooth_derivs"] = self._get_subdiv_smooth_derivs(biome_name, layer_name, asset_name)
        arnold_data["padding"] = self._get_displacement_padding(biome_name, layer_name, asset_name)
        arnold_data["height"] = self._get_displacement_height(biome_name, layer_name, asset_name)
        arnold_data["zero_value"] = self._get_displacement_zero_value(biome_name, layer_name, asset_name)
        arnold_data["autobump"] = self._get_displacement_autobump(biome_name, layer_name, asset_name)
        arnold_data["autobump_visibility"] = self._get_displacement_visibility(biome_name, layer_name, asset_name)
        arnold_data["smoothing"] = self._get_normals_smoothing(biome_name, layer_name, asset_name)

        return arnold_data

    def _get_asset_path(self, biome_name, layer_name, asset_name):
        assets_group_path = biomes_utils.get_assets_group_path(biome_name, layer_name)
        return "|".join((assets_group_path, asset_name))

    def _get_asset_visibility(self, biome_name, layer_name, asset_name):
        """
        Get the visibility value from the scene of the given asset in the given graph
            layer_node_path: dag path of bifrost graph
            asset_name: name of asset
        :Returns: visibility value
        :rtype: bool
        """
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        asset_compound = self._get_asset_compound_name(asset_name)
        visibility_node = nomenclature.ASSET_VISIBILITY_NODE_NAME
        visibility_value = bifrost_utils.get_port_value(layer_graph_path, "/{}/{}".format(asset_compound, visibility_node), "condition")
        return math_utils.string_to_bool(visibility_value)

    def _get_asset_probability(self, biome_name, layer_name, asset_name):
        """
        Get the probability value from the scene of the given asset in the given graph
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
        :Returns: probability value
        :rtype: float
        """
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return float(bifrost_utils.get_port_value(
            layer_graph_path,
            self._get_asset_probability_node_path(asset_name), "value")) / self._get_probability_factor()

    def _get_asset_display(self, biome_name, layer_name, asset_name):
        """
        Gets the display value from the scene of the given asset in the given graph
            biome_name: name of biome
            layer_name: name of layer
            asset_name: name of asset
        :Returns: display value
        :rtype: int
        """
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return int(bifrost_utils.get_port_value(
            layer_graph_path,
            self._get_asset_display_node_path(asset_name),
            "index"
        ))

    def _get_subdiv_type(self, biome_name, layer_name, asset_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        node_path = self._get_asset_arnold_node_path(asset_name)
        return int(bifrost_utils.get_port_value(
            layer_graph_path, node_path, "subdiv_type"))

    def _get_subdiv_iterations(self, biome_name, layer_name, asset_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        node_path = self._get_asset_arnold_node_path(asset_name)
        return bifrost_utils.get_port_value(
            layer_graph_path, node_path, "subdiv_iterations")

    def _get_subdiv_adaptive_error(self, biome_name, layer_name, asset_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        node_path = self._get_asset_arnold_node_path(asset_name)
        return bifrost_utils.get_port_value(
            layer_graph_path, node_path, "subdiv_adaptive_error")

    def _get_subdiv_adaptive_metric(self, biome_name, layer_name, asset_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        node_path = self._get_asset_arnold_node_path(asset_name)
        return int(bifrost_utils.get_port_value(
            layer_graph_path, node_path, "subdiv_adaptive_metric"))

    def _get_subdiv_adaptive_space(self, biome_name, layer_name, asset_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        node_path = self._get_asset_arnold_node_path(asset_name)
        return int(bifrost_utils.get_port_value(
            layer_graph_path, node_path, "subdiv_adaptive_space"))

    def _get_subdiv_frustum_ignore(self, biome_name, layer_name, asset_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        node_path = self._get_asset_arnold_node_path(asset_name)
        return math_utils.string_to_bool(bifrost_utils.get_port_value(
            layer_graph_path, node_path, "subdiv_frustum_ignore"))

    def _get_subdiv_uv_smoothing(self, biome_name, layer_name, asset_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        node_path = self._get_asset_arnold_node_path(asset_name)
        return int(bifrost_utils.get_port_value(
            layer_graph_path, node_path, "subdiv_uv_smoothing"))

    def _get_subdiv_smooth_derivs(self, biome_name, layer_name, asset_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        node_path = self._get_asset_arnold_node_path(asset_name)
        return math_utils.string_to_bool(bifrost_utils.get_port_value(
            layer_graph_path, node_path, "subdiv_smooth_derivs"))

    def _get_displacement_padding(self, biome_name, layer_name, asset_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        node_path = self._get_asset_arnold_node_path(asset_name)
        return bifrost_utils.get_port_value(
            layer_graph_path, node_path, "disp_padding")

    def _get_displacement_height(self, biome_name, layer_name, asset_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        node_path = self._get_asset_arnold_node_path(asset_name)
        return bifrost_utils.get_port_value(
            layer_graph_path, node_path, "disp_height")

    def _get_displacement_zero_value(self, biome_name, layer_name, asset_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        node_path = self._get_asset_arnold_node_path(asset_name)
        return bifrost_utils.get_port_value(
            layer_graph_path, node_path, "disp_zero_value")

    def _get_displacement_autobump(self, biome_name, layer_name, asset_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        node_path = self._get_asset_arnold_node_path(asset_name)
        return math_utils.string_to_bool(bifrost_utils.get_port_value(
            layer_graph_path, node_path, "disp_autobump"))

    def _get_displacement_visibility(self, biome_name, layer_name, asset_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        node_path = self._get_asset_arnold_node_path(asset_name)
        return bifrost_utils.get_port_value(
            layer_graph_path, node_path, "autobump_visibility_by_ray_type")

    def _get_normals_smoothing(self, biome_name, layer_name, asset_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        node_path = self._get_asset_arnold_node_path(asset_name)
        return math_utils.string_to_bool(bifrost_utils.get_port_value(
            layer_graph_path, node_path, "smoothing"))

    def _remove_asset_meshes(self, biome_name, layer_name, asset_name, meshes_paths):
        asset_node = self._get_asset_path(biome_name, layer_name, asset_name)
        for mesh_path in meshes_paths:
            message_attribute_name = maya_utils.get_message_attribute_from_value(asset_node, mesh_path)
            if message_attribute_name:
                cmds.deleteAttr("{}.{}".format(asset_node, message_attribute_name))
        remaining_asset_meshes = self._get_asset_meshes(biome_name, layer_name, asset_name)
        self._set_asset_meshes(biome_name, layer_name, asset_name, remaining_asset_meshes)

    @staticmethod
    def _get_probability_factor():
        return 100
