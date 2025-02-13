import maya.cmds as cmds
from biomes.controller.maya.utils import bifrost_utils, maya_utils
from biomes.utils import nomenclature
from packaging.version import Version

VERSION_231 = "2.3.1"
VERSION_271 = "2.7.1"


def get_layers_graphs_paths_for_biome(biome_path):
    return [obj for obj in cmds.listRelatives(biome_path, ad=True, f=True)
            if cmds.objectType(obj) == "bifrostGraphShape"]


def get_layers_instantiate_graphs_paths_for_biome(biome_path):
    layers_graphs_paths = get_layers_graphs_paths_for_biome(biome_path)
    return [
        graph_path for graph_path in layers_graphs_paths
        if maya_utils.get_object_name_from_path(graph_path) == nomenclature.INSTANTIATE_GRAPH_SHAPE_SUFFIX
    ]


def get_layer_name_from_transform_path(biome_name, transform_path):
    transform_name = maya_utils.get_object_name_from_path(transform_path)
    if transform_name.startswith(biome_name):
        transform_name = transform_name[len(biome_name) + 1:]

    return transform_name


def get_assets_group_path(biome_name, layer_name):
    layer_transform_path = get_layer_group_path(biome_name, layer_name)
    return "|".join((layer_transform_path, nomenclature.ASSETS_GROUP_NAME))


def get_layers_graphs_paths_for_layer(biome_name, layer_name):
    return cmds.listRelatives(
        get_graphs_group_path(biome_name, layer_name),
        ad=True, type="bifrostGraphShape"
    )


def get_layers_transforms_paths_for_biome(biome_name):
    """
    Gets all layer's bifrost nodes for the given biome node
    Args:
        biome_name: name of the biome to retrieve layers nodes
    Returns:
        (list[str]): list of layers nodes
    """
    layers_group_path = get_layers_group_path(biome_name)
    return cmds.listRelatives(layers_group_path, c=True, f=True) or []


def get_layer_names_for_biome(biome_name):
    layers_transforms_paths = get_layers_transforms_paths_for_biome(biome_name)
    return [
        maya_utils.get_object_name_from_path(layer_transform_path) for layer_transform_path in layers_transforms_paths
    ]


def get_instantiate_graph_transform_name(biome_name, layer_name):
    return "{}_{}{}".format(biome_name, layer_name, nomenclature.INSTANTIATE_GRAPH_TRANSFORM_SUFFIX)


def get_instantiate_graph_shape_name(biome_name, layer_name):
    return "{}_{}{}".format(biome_name, layer_name, nomenclature.INSTANTIATE_GRAPH_SHAPE_SUFFIX)


def get_scatter_graph_transform_name(biome_name, layer_name):
    return "{}_{}{}".format(biome_name, layer_name, nomenclature.SCATTER_GRAPH_TRANSFORM_SUFFIX)


def get_scatter_graph_shape_name(biome_name, layer_name):
    return "{}_{}{}".format(biome_name, layer_name, nomenclature.SCATTER_GRAPH_SHAPE_SUFFIX)


def get_scatter_graph_transform_path(biome_name, layer_name):
    graphs_group_path = get_graphs_group_path(biome_name, layer_name)
    return "{}|{}".format(
        graphs_group_path,
        get_scatter_graph_transform_name(biome_name, layer_name)
    )


def get_instantiate_graph_transform_path(biome_name, layer_name):
    graphs_group_path = get_graphs_group_path(biome_name, layer_name)
    return "{}|{}".format(
        graphs_group_path,
        get_instantiate_graph_transform_name(biome_name, layer_name)
    )


def get_scatter_graph_shape_path(biome_name, layer_name):
    scatter_graph_transform_path = get_scatter_graph_transform_path(biome_name, layer_name)
    return "{}|{}".format(
        scatter_graph_transform_path,
        get_scatter_graph_shape_name(biome_name, layer_name)
    )


def get_instantiate_graph_shape_path(biome_name, layer_name):
    instantiate_graph_transform_path = get_instantiate_graph_transform_path(biome_name, layer_name)
    return "{}|{}".format(
        instantiate_graph_transform_path,
        get_instantiate_graph_shape_name(biome_name, layer_name)
    )


def get_graphs_group_path(biome_name, layer_name):
    layer_group_path = get_layer_group_path(biome_name, layer_name)
    return "{}|{}".format(layer_group_path, nomenclature.GRAPHS_GROUP_NAME)


def get_layer_group_path(biome_name, layer_name):
    layers_group_path = get_layers_group_path(biome_name)
    return "{}|{}".format(layers_group_path, layer_name)


def get_layers_group_path(biome_name):
    """
    Gets the layers group path of the given biome
    The biome must exist in the scene
    Args:
        biome_name (str): name of biome
    Returns:
        (str): layers group dag path
    """

    return "|".join((get_biome_transform_path(biome_name), nomenclature.LAYERS_GROUP_NAME))


def get_biome_transform_path(biome_name):
    return cmds.listRelatives(get_biome_node_path(biome_name), p=True, f=True)[0]


def get_biome_node_path(biome_name):
    return cmds.ls(
        "{}_{}".format(
            biome_name,
            nomenclature.BIOME_NODE_TYPE_NAME),
        type=nomenclature.BIOME_NODE_TYPE_NAME,
        l=True)[0]


def get_bifrost_version_to_use():
    maya_bifrost_version = cmds.pluginInfo("bifrostGraph", q=True, v=True)
    maya_bifrost_version = ".".join(maya_bifrost_version.split(".")[:3])
    maya_bifrost_version = Version(maya_bifrost_version)
    version_231 = Version(VERSION_231)
    version_271 = Version(VERSION_271)

    if version_231 <= maya_bifrost_version < version_271:
        return VERSION_231

    elif version_271 < maya_bifrost_version:
        return VERSION_271


def pause_graphs_for_layer(biome_name, layer_name):
    layer_graphs_paths = get_layers_graphs_paths_for_layer(biome_name, layer_name)
    paused_graph = []
    for layer_graph_path in layer_graphs_paths:
        paused_graph.append(bifrost_utils.pause_graph(layer_graph_path))
    if all(paused_graph):
        paused = True
    else:
        paused = False
    return paused


def unpause_graphs_for_layer(biome_name, layer_name):
    layer_graphs_paths = get_layers_graphs_paths_for_layer(biome_name, layer_name)
    for layer_graph_path in layer_graphs_paths:
        bifrost_utils.set_pause_graph(layer_graph_path, False)


def load_plugins():
    maya_utils.load_plugin("bifrostGraph")
    maya_utils.load_plugin("imageSampler")


def get_amino_object_type_from_version():
    version = get_bifrost_version_to_use()
    if version == VERSION_231:
        return "Amino::Object"
    else:
        return "Object"
