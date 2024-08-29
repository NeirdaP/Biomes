import maya.cmds as cmds
from biomes.utils import nomenclature, math_utils
from .utils import bifrost_utils, biomes_utils, maya_utils


class MasksController:
    def __init__(self, biomes_controller, model):
        self.biomes_controller = biomes_controller
        self.model = model

    def add_textures(self, biome_name, layer_name):
        for texture_file_path in maya_utils.get_selected_textures():
            texture_file_node_name = maya_utils.get_object_name_from_path(texture_file_path)
            texture_data = self.model.add_texture(
                biome_name, layer_name, texture_file_node_name, texture_file_node_name
            )
            texture_name = texture_data["name"]

            # Since biome texture node cannot have the same name as the file node, we have to retrieve the created
            # biome texture node, and get his name to update the model with it
            texture_node_name = self._add_texture(biome_name, layer_name, texture_data)
            new_texture_name = self._get_texture_name_from_texture_node_name(texture_node_name)
            if not texture_name == new_texture_name:
                self.model.rename_texture(biome_name, layer_name, texture_name, new_texture_name)

    def remove_textures(self, biome_name, layer_name, texture_names):
        for texture_name in texture_names:
            self.model.remove_texture(biome_name, layer_name, texture_name)
            self._remove_texture(biome_name, layer_name, texture_name)

    @staticmethod
    def assert_selection_for_texture_creation():
        if not maya_utils.get_selected_textures():
            return "Select at least one texture file first"

    def rename_texture(self, biome_name, layer_name, texture_name, new_texture_name):
        new_texture_data = self.model.rename_texture(biome_name, layer_name, texture_name, new_texture_name)
        new_texture_name = new_texture_data["name"]
        self._rename_texture(biome_name, layer_name, texture_name, new_texture_name)
        return new_texture_name

    def get_mask_data(self, biome_name, layer_name):
        return self.model.get_mask_data(biome_name, layer_name)

    def get_textures_data(self, biome_name, layer_name):
        return self.model.get_textures_data(biome_name, layer_name)

    def get_spatial_gradient(self, biome_name, layer_name):
        return self.model.get_spatial_gradient(biome_name, layer_name)

    def get_spatial_gradient_cull(self, biome_name, layer_name):
        return self.model.get_spatial_gradient_cull(biome_name, layer_name)

    def get_spatial_gradient_scale(self, biome_name, layer_name):
        return self.model.get_spatial_gradient_scale(biome_name, layer_name)

    def get_noise_enabled(self, biome_name, layer_name):
        return self.model.get_noise_enabled(biome_name, layer_name)

    def get_noise_display(self, biome_name, layer_name):
        return self.model.get_noise_display(biome_name, layer_name)

    def get_magnitude(self, biome_name, layer_name):
        return self.model.get_magnitude(biome_name, layer_name)

    def get_num_frequencies(self, biome_name, layer_name):
        return self.model.get_num_frequencies(biome_name, layer_name)

    def get_frequency(self, biome_name, layer_name):
        return self.model.get_frequency(biome_name, layer_name)

    def get_ratio(self, biome_name, layer_name):
        return self.model.get_ratio(biome_name, layer_name)

    def get_frequency_ratio(self, biome_name, layer_name):
        return self.model.get_frequency_ratio(biome_name, layer_name)

    def get_time(self, biome_name, layer_name):
        return self.model.get_time(biome_name, layer_name)

    def get_time_ratio(self, biome_name, layer_name):
        return self.model.get_time_ratio(biome_name, layer_name)

    def get_noise_seed(self, biome_name, layer_name):
        return self.model.get_noise_seed(biome_name, layer_name)

    def get_textures_enabled(self, biome_name, layer_name):
        return self.model.get_textures_enabled(biome_name, layer_name)

    def set_spatial_gradient(self, biome_name, layer_name, value):
        self.model.set_spatial_gradient(biome_name, layer_name, value)
        self._set_spatial_gradient(biome_name, layer_name, value)

    def set_spatial_gradient_cull(self, biome_name, layer_name, value):
        self.model.set_spatial_gradient_cull(biome_name, layer_name, value)
        self._set_spatial_gradient_cull(biome_name, layer_name, value)

    def set_spatial_gradient_scale(self, biome_name, layer_name, value):
        self.model.set_spatial_gradient_scale(biome_name, layer_name, value)
        self._set_spatial_gradient_scale(biome_name, layer_name, value)

    def set_noise_enabled(self, biome_name, layer_name, value):
        self.model.set_noise_enabled(biome_name, layer_name, value)
        self._set_noise_enabled(biome_name, layer_name, value)

    def set_noise_display(self, biome_name, layer_name, value):
        self.model.set_noise_display(biome_name, layer_name, value)
        self._set_noise_display(biome_name, layer_name, value)

    def set_magnitude(self, biome_name, layer_name, value):
        self.model.set_magnitude(biome_name, layer_name, value)
        self._set_magnitude(biome_name, layer_name, value)

    def set_num_frequencies(self, biome_name, layer_name, value):
        self.model.set_num_frequencies(biome_name, layer_name, value)
        self._set_num_frequencies(biome_name, layer_name, value)

    def set_frequency(self, biome_name, layer_name, value):
        self.model.set_frequency(biome_name, layer_name, value)
        self._set_frequency(biome_name, layer_name, value)

    def set_ratio(self, biome_name, layer_name, value):
        self.model.set_ratio(biome_name, layer_name, value)
        self._set_ratio(biome_name, layer_name, value)

    def set_frequency_ratio(self, biome_name, layer_name, value):
        self.model.set_frequency_ratio(biome_name, layer_name, value)
        self._set_frequency_ratio(biome_name, layer_name, value)

    def set_time(self, biome_name, layer_name, value):
        self.model.set_time(biome_name, layer_name, value)
        self._set_time(biome_name, layer_name, value)

    def set_time_ratio(self, biome_name, layer_name, value):
        self.model.set_time_ratio(biome_name, layer_name, value)
        self._set_time_ratio(biome_name, layer_name, value)

    def set_noise_seed(self, biome_name, layer_name, value):
        self.model.set_noise_seed(biome_name, layer_name, value)
        self._set_noise_seed(biome_name, layer_name, value)

    def set_textures_enabled(self, biome_name, layer_name, value):
        self.model.set_textures_enabled(biome_name, layer_name, value)
        self._set_textures_enabled(biome_name, layer_name, value)

    def set_layer_mask_data(self, biome_name, layer_name, mask_data):
        self._set_spatial_gradient(biome_name, layer_name, mask_data["spatial_gradient"])
        self._set_spatial_gradient_cull(biome_name, layer_name, mask_data["spatial_gradient_cull"])
        self._set_spatial_gradient_scale(biome_name, layer_name, mask_data["spatial_gradient_scale"])

    def get_layer_mask_data_from_scene(self, biome_name, layer_name):
        mask_data = self.model.get_default_mask_data()

        mask_data["spatial_gradient"] = self._get_spatial_gradient(biome_name, layer_name)
        mask_data["spatial_gradient_cull"] = self._get_spatial_gradient_cull(biome_name, layer_name)
        mask_data["spatial_gradient_scale"] = self._get_spatial_gradient_scale(biome_name, layer_name)
        mask_data["noise_enabled"] = self._get_noise_enabled(biome_name, layer_name)
        mask_data["noise_display"] = self._get_noise_display(biome_name, layer_name)
        mask_data["magnitude"] = self._get_magnitude(biome_name, layer_name)
        mask_data["num_frequencies"] = self._get_num_frequencies(biome_name, layer_name)
        mask_data["frequency"] = self._get_frequency(biome_name, layer_name)
        mask_data["ratio"] = self._get_ratio(biome_name, layer_name)
        mask_data["frequency_ratio"] = self._get_frequency_ratio(biome_name, layer_name)
        mask_data["time"] = self._get_time(biome_name, layer_name)
        mask_data["time_ratio"] = self._get_time_ratio(biome_name, layer_name)
        mask_data["noise_seed"] = self._get_noise_seed(biome_name, layer_name)
        mask_data["textures_enabled"] = self._get_textures_enabled(biome_name, layer_name)
        mask_data["textures"] = self._get_textures_data(biome_name, layer_name)

        return mask_data

    @staticmethod
    def _get_texture_input_node_name(texture_name):
        return "TEXTURE_{}_input".format(texture_name)

    @staticmethod
    def _get_texture_output_node_name(texture_name):
        return "TEXTURE_{}_output".format(texture_name)

    @staticmethod
    def _get_image_sample_node_name(texture_name):
        return "{}_image_sampler".format(texture_name)

    @staticmethod
    def _get_sample_texture_data_node_name(texture_name):
        return "{}_sample_texture_data".format(texture_name)

    @staticmethod
    def _get_convert_texture_data_node_name(texture_name):
        return "{}_convert_texture_data".format(texture_name)

    @staticmethod
    def _add_texture_attribute(texture_node_path, file_node_path):
        message_attribute_name = maya_utils.get_next_available_message_name(texture_node_path)
        cmds.addAttr(
            texture_node_path,
            ln=message_attribute_name,
            at="message"
        )

        cmds.connectAttr("{}.message".format(file_node_path), "{}.{}".format(texture_node_path, message_attribute_name))

    def _get_textures_group_path(self, biome_name, layer_name):
        layer_transform_path = biomes_utils.get_layer_group_path(biome_name, layer_name)
        return "|".join((layer_transform_path, self._get_textures_group_name()))

    def _get_texture_name_from_texture_node_name(self, texture_node_name):
        texture_name = texture_node_name
        if texture_name.startswith(self._get_texture_node_prefix()):
            texture_name = texture_name[len(self._get_texture_node_prefix()):]
        return texture_name

    @staticmethod
    def _get_textures_group_name():
        return nomenclature.TEXTURES_GROUP_NAME

    def _add_texture(self, biome_name, layer_name, texture_data):
        texture_name = texture_data["name"]
        file_node = texture_data["file_node"]
        textures_group_path = self._get_textures_group_path(biome_name, layer_name)

        # Make sure textures group exists
        if not cmds.objExists(textures_group_path):
            parent = "|".join(textures_group_path.split("|")[:-1])
            group_name = self._get_textures_group_name()
            cmds.group(name=group_name, parent=parent, em=True)

        # Create empty group that represents the texture in the scene
        texture_prefix = self._get_texture_node_prefix()
        texture_node_name = cmds.group(name="{}{}".format(texture_prefix, texture_name), em=True, p=textures_group_path)

        # Add a custom attribute and connect it to the texture file node
        self._add_texture_attribute(texture_node_name, file_node)

        # Add bifrost nodes to make a mask with the texture

        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        instantiate_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        texture_input_node_name = self._get_texture_input_node_name(texture_name)
        texture_output_node_name = self._get_texture_output_node_name(texture_name)

        # Add texture input node to get the filename from the texture file node

        bifrost_utils.add_input_node(
            scatter_graph_path,
            name=texture_input_node_name,
         )
        filename_port_name = "{}_filename".format(texture_name)
        bifrost_utils.add_output_port(
            scatter_graph_path,
            node="/" + texture_input_node_name,
            port_name=filename_port_name,
            output_type="string"
        )

        # Add sample texture data node for this texture and connect filename port of the created input
        sample_texture_data_node_name = self._get_sample_texture_data_node_name(texture_name)

        bifrost_utils.add_node(
            scatter_graph_path,
            "BifrostGraph,Biomes::Texture,sample_texture_data",
            name=sample_texture_data_node_name
        )
        bifrost_utils.connect_ports(
            scatter_graph_path,
            source_port="/{}.{}".format(texture_input_node_name, filename_port_name),
            destination_port="/{}.filename".format(sample_texture_data_node_name)
        )

        # Connect outmesh and locations input ports of the sample_texture_data node

        bifrost_utils.connect_ports(
            scatter_graph_path,
            source_port="/scatter_points.geo_locations",
            destination_port="/{}.locations".format(sample_texture_data_node_name)
        )
        bifrost_utils.connect_ports(
            scatter_graph_path,
            source_port="/update_face_normals.out_mesh",
            destination_port="/{}.geometry".format(sample_texture_data_node_name)
        )

        # Add an output node and port to pass the arguments

        bifrost_utils.add_output_node(
            scatter_graph_path,
            name=texture_output_node_name,
        )
        arguments_port_name = "{}_arguments".format(texture_name)
        bifrost_utils.add_input_port(
            scatter_graph_path,
            node="/" + texture_output_node_name,
            port_name=arguments_port_name,
            input_type="array<string>"
        )

        # Connect the attribute arguments of the sample_texture_data node to the created port
        bifrost_utils.connect_ports(
            scatter_graph_path,
            source_port="/{}.arguments".format(sample_texture_data_node_name),
            destination_port="/{}.{}".format(texture_output_node_name, arguments_port_name)
        )

        # Connect the fileTextureName (containing the path of the texture)
        # of the file node to the filename input of the graph
        cmds.connectAttr(
            "{}.fileTextureName".format(file_node),
            "{}.{}".format(scatter_graph_path, filename_port_name)
        )
        # Create image sampler and connect arguments of the scatter graph to it
        image_sampler_node_name = self._get_image_sample_node_name(texture_name)
        cmds.createNode(
            "imageSampler",
            name=image_sampler_node_name
        )
        cmds.connectAttr(
            "{}.{}".format(scatter_graph_path, arguments_port_name),
            "{}.arguments".format(image_sampler_node_name)
        )
        # Add input port in the instantiate graph to retrieve sample data
        sample_data_port_name = "{}_sampleData".format(texture_name)
        bifrost_utils.add_input_node(
            instantiate_graph_path,
            name=texture_input_node_name
        )

        bifrost_utils.add_output_port(
            instantiate_graph_path,
            node="/" + texture_input_node_name,
            port_name=sample_data_port_name
        )
        # Create a convert_texture_data node in the instantiate graph
        convert_texture_data_node_name = self._get_convert_texture_data_node_name(texture_name)
        bifrost_utils.add_node(
            instantiate_graph_path,
            node_type="BifrostGraph,Biomes::Texture,convert_texture_data",
            name=convert_texture_data_node_name
        )
        # Connect the created sample data input port to the sampleData port of the convert_texture_data node
        bifrost_utils.connect_ports(
            instantiate_graph_path,
            source_port="/{}.{}".format(texture_input_node_name, sample_data_port_name),
            destination_port="/{}.sampleData".format(convert_texture_data_node_name)
        )

        # Connect the convert_texture_data node to the multiply textures node
        multiply_port_name = "multiply_{}".format(texture_name)
        bifrost_utils.add_input_port(
            instantiate_graph_path,
            node="/multiply_textures",
            port_name=multiply_port_name
        )
        bifrost_utils.connect_ports(
            instantiate_graph_path,
            source_port="/{}.output".format(convert_texture_data_node_name),
            destination_port="/multiply_textures.{}".format(multiply_port_name)
        )

        # Connect the sample data of the imageSampler to the instantiate graph input
        cmds.connectAttr(
            "{}.sampleData".format(image_sampler_node_name),
            "{}.{}".format(instantiate_graph_path, sample_data_port_name)
        )
        return texture_node_name

    def _remove_texture(self, biome_name, layer_name, texture_name):
        texture_path = self._get_texture_path(biome_name, layer_name, texture_name)
        cmds.delete(texture_path)

        # Remove bifrost nodes
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        instantiate_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)

        texture_input_node_name = self._get_texture_input_node_name(texture_name)
        texture_output_node_name = self._get_texture_output_node_name(texture_name)
        sample_texture_node_name = self._get_sample_texture_data_node_name(texture_name)
        for node in [texture_input_node_name, texture_output_node_name, sample_texture_node_name]:
            bifrost_utils.remove_node(
                scatter_graph_path,
                node=node
            )

        convert_texture_data_node_name = self._get_convert_texture_data_node_name(texture_name)
        for node in [texture_input_node_name, convert_texture_data_node_name]:
            bifrost_utils.remove_node(
                instantiate_graph_path,
                node=node
            )

        # Remove imageSampler node
        image_sampler_node_name = self._get_image_sample_node_name(texture_name)
        cmds.delete(image_sampler_node_name)

    def _set_spatial_gradient(self, biome_name, layer_name, value):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(graph_path, "/spatial_gradient_on_off", "value", math_utils.bool_to_string(value))
        self._toggle_spatial_gradient_visibility(biome_name, layer_name, value)

    @staticmethod
    def _set_spatial_gradient_cull(biome_name, layer_name, value):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            graph_path,
            "/spatial_gradient/spatial_gradient_cull_on_off",
            "condition",
            math_utils.bool_to_string(value)
        )

    @staticmethod
    def _set_spatial_gradient_scale(biome_name, layer_name, value):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            graph_path,
            "/spatial_gradient/spatial_gradient_scale_on_off",
            "condition",
            math_utils.bool_to_string(value)
        )

    @staticmethod
    def _set_noise_enabled(biome_name, layer_name, value):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            graph_path,
            "/noise_on_off",
            "condition",
            math_utils.bool_to_string(value)
        )

    @staticmethod
    def _set_noise_display(biome_name, layer_name, value):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            graph_path,
            "/noise_display_on_off",
            "condition",
            math_utils.bool_to_string(value)
        )

    @staticmethod
    def _set_magnitude(biome_name, layer_name, value):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            graph_path,
            "/noise/fractal_noise",
            "magnitude",
            value
        )

    @staticmethod
    def _set_num_frequencies(biome_name, layer_name, value):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            graph_path,
            "/noise/fractal_noise",
            "num_frequencies",
            value
        )

    @staticmethod
    def _set_frequency(biome_name, layer_name, value):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            graph_path,
            "/noise/fractal_noise",
            "frequency",
            value
        )

    @staticmethod
    def _set_ratio(biome_name, layer_name, value):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            graph_path,
            "/noise/fractal_noise",
            "ratio",
            value
        )

    @staticmethod
    def _set_frequency_ratio(biome_name, layer_name, value):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            graph_path,
            "/noise/fractal_noise",
            "frequency_ratio",
            value
        )

    @staticmethod
    def _set_time(biome_name, layer_name, value):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            graph_path,
            "/noise/fractal_noise",
            "time",
            value
        )

    @staticmethod
    def _set_time_ratio(biome_name, layer_name, value):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            graph_path,
            "/noise/fractal_noise",
            "time_ratio",
            value
        )

    @staticmethod
    def _set_noise_seed(biome_name, layer_name, value):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            graph_path,
            "/noise/fractal_noise",
            "seed",
            value
        )

    @staticmethod
    def _set_textures_enabled(biome_name, layer_name, value):
        graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        bifrost_utils.set_port_value(
            graph_path,
            "/textures_on_off",
            "condition",
            math_utils.bool_to_string(value)
        )

    def _toggle_spatial_gradient_visibility(self, biome_name, layer_name, visible):
        spatial_gradient_group_path = self._get_spatial_gradient_group_path(biome_name, layer_name)
        cmds.setAttr("{}.v".format(spatial_gradient_group_path), visible)

    @staticmethod
    def _get_spatial_gradient_group_path(biome_name, layer_name):

        spatial_gradient_group = nomenclature.SPATIAL_GRADIENT_GROUP_NAME
        layer_transform_path = biomes_utils.get_layer_group_path(biome_name, layer_name)
        return "{}|{}".format(layer_transform_path, spatial_gradient_group)

    @staticmethod
    def _get_texture_node_prefix():
        return nomenclature.TEXTURE_NODE_PREFIX

    def _rename_texture(self, biome_name, layer_name, texture_name, new_texture_name):
        texture_path = self._get_texture_path(biome_name, layer_name, texture_name)
        cmds.rename(texture_path, "{}{}".format(self._get_texture_node_prefix(), new_texture_name))

        # Rename bifrost nodes
        scatter_graph_path = biomes_utils.get_scatter_graph_shape_path(biome_name, layer_name)
        instantiate_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)

        old_input_texture_node_name = self._get_texture_input_node_name(texture_name)
        new_input_texture_node_name = self._get_texture_input_node_name(new_texture_name)
        old_output_texture_node_name = self._get_texture_output_node_name(texture_name)
        new_output_texture_node_name = self._get_texture_output_node_name(new_texture_name)
        old_sample_texture_data_node_name = self._get_sample_texture_data_node_name(texture_name)
        new_sample_texture_data_node_name = self._get_sample_texture_data_node_name(new_texture_name)

        for old_node_name, new_node_name in zip(
            [
                old_input_texture_node_name,
                old_output_texture_node_name,
                old_sample_texture_data_node_name
            ],
            [
                new_input_texture_node_name,
                new_output_texture_node_name,
                new_sample_texture_data_node_name
            ]
        ):
            bifrost_utils.rename_node(
                scatter_graph_path,
                node_name=old_node_name,
                new_node_name=new_node_name
            )

        old_convert_texture_data_node_name = self._get_convert_texture_data_node_name(texture_name)
        new_convert_texture_data_node_name = self._get_convert_texture_data_node_name(new_texture_name)

        for old_node_name, new_node_name in zip(
            [
                old_input_texture_node_name,
                old_convert_texture_data_node_name
            ],
            [
                new_input_texture_node_name,
                new_convert_texture_data_node_name
            ]
        ):
            bifrost_utils.rename_node(
                instantiate_graph_path,
                node_name=old_node_name,
                new_node_name=new_node_name
            )

        # Rename imageSampler node
        old_image_sample_node_name = self._get_image_sample_node_name(texture_name)
        new_image_sample_node_name = self._get_image_sample_node_name(new_texture_name)
        cmds.rename(old_image_sample_node_name, new_image_sample_node_name)

    def _get_texture_path(self, biome_name, layer_name, texture_name):
        textures_group_path = self._get_textures_group_path(biome_name, layer_name)
        texture_prefix = self._get_texture_node_prefix()
        texture_name = "{}{}".format(texture_prefix, texture_name)
        return "|".join((textures_group_path, texture_name))

    @staticmethod
    def _get_spatial_gradient(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return math_utils.string_to_bool(bifrost_utils.get_port_value(
            layer_graph_path,
            "/spatial_gradient_on_off",
            "value")
        )

    @staticmethod
    def _get_spatial_gradient_cull(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return math_utils.string_to_bool(bifrost_utils.get_port_value(
            layer_graph_path,
            "/spatial_gradient/spatial_gradient_cull_on_off",
            "condition")
        )

    @staticmethod
    def _get_spatial_gradient_scale(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return math_utils.string_to_bool(bifrost_utils.get_port_value(
            layer_graph_path,
            "/spatial_gradient/spatial_gradient_scale_on_off",
            "condition")
        )

    @staticmethod
    def _get_noise_enabled(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return math_utils.string_to_bool(bifrost_utils.get_port_value(
            layer_graph_path,
            "/noise_on_off",
            "condition")
        )

    @staticmethod
    def _get_noise_display(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return math_utils.string_to_bool(bifrost_utils.get_port_value(
            layer_graph_path,
            "/noise_display_on_off",
            "condition"
        ))

    @staticmethod
    def _get_magnitude(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return bifrost_utils.get_port_value(
            layer_graph_path,
            "/noise/fractal_noise",
            "magnitude"
        )

    @staticmethod
    def _get_num_frequencies(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return bifrost_utils.get_port_value(
            layer_graph_path,
            "/noise/fractal_noise",
            "num_frequencies"
        )

    @staticmethod
    def _get_frequency(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return bifrost_utils.get_port_value(
            layer_graph_path,
            "/noise/fractal_noise",
            "frequency"
        )

    @staticmethod
    def _get_ratio(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return bifrost_utils.get_port_value(
            layer_graph_path,
            "/noise/fractal_noise",
            "ratio"
        )

    @staticmethod
    def _get_frequency_ratio(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return bifrost_utils.get_port_value(
            layer_graph_path,
            "/noise/fractal_noise",
            "frequency_ratio"
        )

    @staticmethod
    def _get_time(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return bifrost_utils.get_port_value(
            layer_graph_path,
            "/noise/fractal_noise",
            "time"
        )

    @staticmethod
    def _get_time_ratio(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return bifrost_utils.get_port_value(
            layer_graph_path,
            "/noise/fractal_noise",
            "time_ratio"
        )

    @staticmethod
    def _get_noise_seed(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return bifrost_utils.get_port_value(
            layer_graph_path,
            "/noise/fractal_noise",
            "seed"
        )

    @staticmethod
    def _get_textures_enabled(biome_name, layer_name):
        layer_graph_path = biomes_utils.get_instantiate_graph_shape_path(biome_name, layer_name)
        return bifrost_utils.get_port_value(
            layer_graph_path,
            "/textures_on_off",
            "condition"
        )

    def _get_textures_data(self, biome_name, layer_name):
        textures_group_path = self._get_textures_group_path(biome_name, layer_name)
        textures_data = dict()
        for texture_name in cmds.listRelatives(textures_group_path, c=True) or []:
            if texture_name.startswith(nomenclature.TEXTURE_NODE_PREFIX):
                texture_name = texture_name[len(nomenclature.TEXTURE_NODE_PREFIX):]
            texture_data = self.model.get_default_texture_data(texture_name)
            textures_data[texture_name] = texture_data
        return textures_data
