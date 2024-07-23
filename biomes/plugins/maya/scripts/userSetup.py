import maya.cmds as cmds

if not cmds.about(batch=True):
    from maya import utils
    from biomes.plugins.maya.scripts import menu
    utils.executeDeferred(menu.install_main_menu)
