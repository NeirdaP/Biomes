from qtpy import QtWidgets, QtCore
from maya.app.general.mayaMixin import MayaQWidgetDockableMixin


class MayaDock(MayaQWidgetDockableMixin, QtWidgets.QWidget):

    def __init__(self, widget, parent=None):
        super(MayaDock, self).__init__(parent)
        self.setLayout(QtWidgets.QVBoxLayout())
        self.widget = widget
        self.setWidget(self.widget)
        # self.workspace_control = window_title + "WorkspaceControl"
        self.settings = QtCore.QSettings()

    def setWidget(self, widget):
        child = self.layout().takeAt(0)
        while child:
            child.deleteLater()
            child = self.layout().takeAt(0)
        self.setWindowTitle(widget.windowTitle())
        self.setWindowIcon(widget.windowIcon())
        self.layout().addWidget(widget)

    def show(self, *args, **kwargs):

        super().show(*args, **kwargs)

        if "dockable" in kwargs:
            if kwargs["dockable"]:
                QtWidgets.QWidget.setWindowIcon(self.parent().parent().parent().parent().parent(),
                                                self.widget.windowIcon())

    def show_dock(self):
        import maya.cmds as cmds

        self.show(dockable=True)
        """
        self.workspace_control = self.objectName() + "WorkspaceControl"
        workspaces = cmds.lsUI(type="workspaceControl")
        sibling_workspace = ''

        if cmds.workspaceControl(self.workspace_control, q=True, exists=True):  # Check if workspace exists
            for workspace in workspaces:
                if not cmds.workspaceControl(workspace, q=True, exists=True):
                    continue
                if not cmds.workspaceControl(workspace, q=True, visible=True):
                    continue
                if "ChannelBoxLayerEditor" in workspace:
                    sibling_workspace = workspace
                    break
            # Put the workspace_control into the ChannelBoxLayer tab
            if sibling_workspace:
                cmds.workspaceControl(self.workspace_control, e=True,
                                      tabToControl=[sibling_workspace, -1])
        
        return self
        """


