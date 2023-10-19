from qtpy import QtWidgets
from qtpy import QtCore
from qtpy import QtGui
from biomes.ui.biomes_widgets import SettingsWidget


class CurveScene(QtWidgets.QGraphicsScene):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.curve_item = None
        self.selection_lines = None
        self.selected_point = None
        self.selection_square = None
        self.margin = 20
        self.interpolation = 0
        self.setSceneRect(QtCore.QRect(0, 0, 200, 200))

        self.draw_ruler()

        start = self.create_point_item(QtCore.QPoint(self.margin, self.height() - self.margin))
        end = self.create_point_item(QtCore.QPoint(self.width() - self.margin, self.margin))
        self.points = [start, end]  # List to store the points on the curve
        self.draw_curve()

    def draw_ruler(self):

        path = QtGui.QPainterPath()
        # Left line
        path.moveTo(self.margin, 0)
        path.lineTo(self.margin, self.height())

        # Right line
        path.moveTo(self.width() - self.margin, 0)
        path.lineTo(self.width() - self.margin, self.height())

        # Top line
        path.moveTo(0, self.margin)
        path.lineTo(self.width(), self.margin)

        # Bot line
        path.moveTo(0, self.height() - self.margin)
        path.lineTo(self.width(), self.height() - self.margin)

        self.addPath(path)
        zero_text = self.addText("0")
        zero_text.setPos(0, self.height() - self.margin)

        x_one_text = self.addText("1")
        x_one_text.setPos(self.width(), self.height() - self.margin)

        y_one_text = self.addText("1")
        y_one_text.setPos(self.margin, self.margin)

    def get_selected_point(self):
        return self.selected_point

    def get_selected_point_index(self):
        for i, point in enumerate(self.points):
            if self.selected_point is point:
                return i

    def get_selected_point_x(self):
        if self.selected_point:
            return self.selected_point.x()

    def get_selected_point_y(self):
        if self.selected_point:
            return self.selected_point.y()

    def get_selected_point_tangent(self):
        return "AGAGAG"

    def drawBackground(self, painter, rect):
        # Fill the background with the specified color
        painter.fillRect(rect, QtGui.QColor(120, 120, 120))
        painter.fillRect(QtCore.QRect(0, 0, self.width(), self.height()), QtGui.QColor(80, 80, 80))

    def mousePressEvent(self, event):
        if event.button() == QtCore.Qt.LeftButton:
            # Check if click collides with the curve
            collision_rect = self.addRect(
                event.scenePos().x() - 5,
                event.scenePos().y() - 5,
                10,
                10,
                pen=QtGui.QPen(QtCore.Qt.PenStyle.NoPen)
            )

            if self.curve_item and collision_rect.collidesWithItem(self.curve_item):
                # Check if point exists at position
                for point in self.points:
                    if point.isUnderMouse():
                        self.selected_point = point
                        self.draw_selected_point()
                        continue
                if not self.selected_point:
                    # Create a new point item at the mouse position
                    point_item = self.create_point_item(event.scenePos())
                    point_index = self.get_point_index_from_pos(point_item)
                    self.points.insert(point_index, point_item)
                    self.selected_point = point_item
                    # Redraw the curve
                    self.update_view()
            # else:
            #     # Create a selection square
            #     if self.selection_square:
            #         self.removeItem(self.selection_square)
            #     self.selection_square = self.addRect(
            #         event.scenePos().x(),
            #         event.scenePos().y(),
            #         1,
            #         1,
            #         pen=QtGui.QPen(QtCore.Qt.PenStyle.DashLine)
            #     )
            self.removeItem(collision_rect)

    def mouseMoveEvent(self, event):
        if event.buttons() == QtCore.Qt.LeftButton:
            if self.selected_point:
                # Move the point item when dragging
                point_position = event.scenePos()
                if point_position.x() > self.width() - self.margin:
                    point_position.setX(self.width() - self.margin)
                if point_position.x() < self.margin:
                    point_position.setX(self.margin)
                if point_position.y() > self.height() - self.margin:
                    point_position.setY(self.height() - self.margin)
                if point_position.y() < self.margin:
                    point_position.setY(self.margin)

                self.selected_point.setPos(point_position)
                self.update_point_order(self.selected_point)

            # if self.selection_square:
            #     new_rect = self.selection_square.rect()
            #     new_rect.setBottomRight(
            #         QtCore.QPoint(event.scenePos().x(), event.scenePos().y())
            #     )
            #     self.selection_square.setRect(new_rect)

            # Redraw the curve
            self.update_view()

    def mouseReleaseEvent(self, event):
        self.selected_point = None
        if self.selection_square:
            self.removeItem(self.selection_square)
            self.selection_square = None

    def update_point_order(self, point):
        self.points.remove(point)
        index = self.get_point_index_from_pos(point)
        if index > len(self.points):
            self.points.append(point)
        else:
            self.points.insert(index, point)

    def get_point_index_from_pos(self, point):
        x_pos = point.x()
        index = 0
        for index, point in enumerate(self.points):
            point_x_pos = point.x()

            if x_pos < point_x_pos:
                break

        if index == len(self.points) - 1 and self.points[index].x() < x_pos:
            index = len(self.points)
        return index

    def create_point_item(self, position):
        brush = QtGui.QBrush(
                    QtGui.QColor(255, 255, 255),
                    QtCore.Qt.BrushStyle.SolidPattern
        )
        pen = QtGui.QPen(QtCore.Qt.PenStyle.NoPen)

        point_item = self.addEllipse(
            -5,
            -5,
            10,
            10,
            brush=brush,
            pen=pen
        )
        point_item.setPos(position)
        return point_item

    def update_view(self):
        self.draw_curve()
        if self.selected_point:
            self.draw_selected_point()

    def draw_curve(self):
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
                path.lineTo(self.points[i+1].scenePos())

        # Create a curve item and set its path
        if self.curve_item is None:
            self.curve_item = self.addPath(path, QtGui.QPen(QtCore.Qt.blue, 2))
        else:
            self.curve_item.setPath(path)

    def draw_selected_point(self):
        if self.selection_lines:
            pass
            self.removeItem(self.selection_lines)
        path = QtGui.QPainterPath()
        path.moveTo(self.selected_point.x(), 0)
        path.lineTo(self.selected_point.x(), self.height())
        path.moveTo(0, self.selected_point.y())
        path.lineTo(self.width(), self.selected_point.y())
        pen = QtGui.QPen(QtCore.Qt.PenStyle.DashLine)
        self.selection_lines = self.addPath(path, pen)


class CurveSettings(SettingsWidget):
    def __init__(self, curve_scene):
        super().__init__(None, None)
        self.selected_point = self.add_float("Selected point")
        self.x_value = self.add_float("X")
        self.y_value = self.add_float("Y")
        self.interpolation = self.add_combo_box("Interpolation")
        self.interpolation.addItems(["Constant", "Bezier", "Linear"])

        self.selected_point.textChanged.connect(self._on_selected_point_changed)
        self.x_value.textChanged.connect(self._on_x_value_changed)
        self.y_value.textChanged.connect(self._on_y_value_changed)
        self.interpolation.currentTextChanged.connect(self._on_interpolation_changed)

    def set_selected_point(self, index):
        self.selected_point.setText(str(index))

    def set_x_value(self, value):
        self.selected_point.setText(str(value))

    def set_y_value(self, value):
        self.selected_point.setText(str(value))

    def set_interpolation(self, value):
        pass

    def on_selection_changed(self, point):
        self.selected_point.setText()

    def _on_selected_point_changed(self):
        pass

    def _on_position_changed(self):
        pass

    def _on_x_value_changed(self):
        pass

    def _on_y_value_changed(self):
        pass

    def _on_interpolation_changed(self):
        pass


class InterpolationCurve(QtWidgets.QWidget):
    
    def __init__(self, parent=None, flags=QtCore.Qt.Dialog):
        super().__init__(parent, flags)
        self.view = QtWidgets.QGraphicsView(parent=self)
        self.view.setVerticalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.view.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)

        self.view.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        self.curve_scene = CurveScene(parent=self)

        self.view.setScene(self.curve_scene)
        self.view.setSceneRect(self.curve_scene.sceneRect())
        self.view.setRenderHint(QtGui.QPainter.Antialiasing)
        self.curve_settings = CurveSettings(self.curve_scene)

        self.setLayout(QtWidgets.QVBoxLayout())
        self.layout().addWidget(self.view)
        self.layout().addWidget(self.curve_settings)


if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    curve_editor = InterpolationCurve()
    curve_editor.show()
    app.exec_()
