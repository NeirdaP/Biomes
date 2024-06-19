import maya.cmds as cmds

MENU_NAME = "biomes"
MENU_LABEL = "Biomes"


def open_biomes(args):
    from biomes.biomes_for_maya import show_biomes_for_maya
    print(args)
    show_biomes_for_maya()


def install_main_menu():
    if cmds.menu(MENU_NAME, exists=True):
        cmds.deleteUI(MENU_NAME, menu=True)

    cmds.menu(MENU_NAME, label=MENU_LABEL, parent="MayaWindow")
    cmds.menuItem(label="Open Biomes", command=open_biomes)

