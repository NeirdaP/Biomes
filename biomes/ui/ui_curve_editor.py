from qtpy import QtWidgets
from qtpy import QtCore
from qtpy import QtGui


class CurveScene(QtWidgets.QGraphicsScene):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.curve_item = None
        self.interpolation = 0
        start = self.createPointItem(QtCore.QPoint(100, 0))
        end = self.createPointItem(QtCore.QPoint(0, 100))
        self.points = [start, end]  # List to store the points on the curve
        self.updateCurve()

    def mousePressEvent(self, event):
        if event.button() == QtCore.Qt.LeftButton:
            # Check if point exists at position

            # Create a new point item at the mouse position
            point_item = self.createPointItem(event.scenePos())
            self.points.append(point_item)

            # Redraw the curve
            self.updateCurve()

    def mouseMoveEvent(self, event):
        if event.buttons() == QtCore.Qt.LeftButton:
            # Move the point item when dragging
            for point in self.points:
                if point.isUnderMouse():
                    point.setPos(event.scenePos())

            # Redraw the curve
            self.updateCurve()

    def createPointItem(self, position):
        point_item = self.addEllipse(-5, -5, 10, 10)
        point_item.setPos(position)
        return point_item

    def updateCurve(self):
        if self.curve_item:
            self.removeItem(self.curve_item)

        if len(self.points) < 2:
            return

        # Create a painter path and add Bezier curves between points
        path = QtGui.QPainterPath()
        path.moveTo(self.points[0].scenePos())
        if self.interpolation:
            for i in range(len(self.points) - 1):
                p1 = self.points[i].scenePos()
                p4 = self.points[i + 1].scenePos()
                dx = (p4.x() - p1.x()) * 0.2  # Adjust the control point distance here

                p2 = p1 + QtCore.QPointF(dx, 0)
                p3 = p4 - QtCore.QPointF(dx, 0)
                path.cubicTo(p2, p3, p4)
        else:
            for i in range(len(self.points) - 1):
                path.lineTo(self.points[i+1].scenePos() )

        # Create a curve item and set its path
        self.curve_item = self.addPath(path, QtGui.QPen(QtCore.Qt.blue, 2))


if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    view = QtWidgets.QGraphicsView()
    scene = CurveScene()
    view.setScene(scene)
    view.setRenderHint(QtGui.QPainter.Antialiasing)
    view.show()
    app.exec_()
