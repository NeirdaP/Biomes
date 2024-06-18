from qtpy import QtWidgets
from qtpy import QtCore
from qtpy import QtGui
from biomes.ui.biomes_widgets import SettingsWidget
from biomes.ui import biomes_css
from biomes.utils import utils


class CurvePresets(QtWidgets.QToolButton):
    def __init__(self, controller, parent=None):
        super().__init__(parent)
        self.controller = controller

        self.setIcon(utils.get_icon("burger_menu"))
        menu = QtWidgets.QMenu(self)

        linear = QtWidgets.QAction("Linear", self)
        inverse_linear = QtWidgets.QAction("Inverse linear", self)
        exponential = QtWidgets.QAction("Exponential", self)
        inverse_exponential = QtWidgets.QAction("Inverse exponential", self)
        bell = QtWidgets.QAction("Bell", self)

        linear.triggered.connect(self.linear_triggered)
        inverse_linear.triggered.connect(self.inverse_linear_triggered)
        exponential.triggered.connect(self.exponential_triggered)
        inverse_exponential.triggered.connect(self.inverse_exponential_triggered)
        bell.triggered.connect(self.bell_triggered)

        menu.addActions([
            linear,
            inverse_linear,
            exponential,
            inverse_exponential,
            bell
        ])
        self.setMenu(menu)
        self.setPopupMode(QtWidgets.QToolButton.InstantPopup)
        self.clicked.connect(menu.show())

    def linear_triggered(self):
        self.controller.load_linear_preset()

    def inverse_linear_triggered(self):
        self.controller.load_inverse_linear_preset()

    def exponential_triggered(self):
        self.controller.load_exponential_preset()

    def inverse_exponential_triggered(self):
        self.controller.load_inverse_exponential_preset()

    def bell_triggered(self):
        self.controller.load_bell_preset()


class CurvePoint(QtWidgets.QGraphicsEllipseItem):
    """
    Represents a point of the curve in the CurveScene
    """
    CONSTANT = 0
    LINEAR = 1
    CUBIC = 2

    def __init__(
            self,
            x_value,
            y_value,
            width,
            height,
            interpolation=CUBIC,
            parent=None):
        """
        :param int x_value: x position
        :param int y_value: y position
        :param int width: width of the rect in which the ellipse is contained
        :param int height: height of the rect in which the ellipse is contained
        :param QtGui.QPen pen: pen (optional)
        :param QtGui.QBrush brush: brush (optional)
        :param QtWidgets.QWidget or None parent: parent widget (optional)
        """
        self.x_value = x_value
        self.y_value = y_value
        rect_x = int(0 - width / 2)
        rect_y = int(0 - height / 2)
        rect = QtCore.QRect(rect_x, rect_y, width, height)
        tangent_size = int(width * 0.75)
        tangent_pos = int(0 - tangent_size / 2)
        tangent_start_rect = QtCore.QRect(tangent_pos, tangent_pos, tangent_size, tangent_size)
        tangent_end_rect = QtCore.QRect(tangent_pos, tangent_pos, tangent_size, tangent_size)

        super().__init__(rect, parent)
        tangent_offset = 50

        tangent_brush = QtGui.QBrush(
            QtGui.QColor(20, 20, 50),
            QtCore.Qt.BrushStyle.SolidPattern
        )
        tangent_pen = QtGui.QPen(
            QtGui.QColor(255, 255, 255),
        )

        self.start_tangent = QtWidgets.QGraphicsRectItem(tangent_start_rect, parent=self)

        self.end_tangent = QtWidgets.QGraphicsRectItem(tangent_end_rect, parent=self)
        self.start_tangent.setBrush(tangent_brush)
        self.end_tangent.setBrush(tangent_brush)
        self.start_tangent.setPen(tangent_pen)
        self.end_tangent.setPen(tangent_pen)
        self.start_tangent.setRotation(45)
        self.end_tangent.setRotation(45)

        self.start_tangent.setPos(-tangent_offset, 0)
        self.end_tangent.setPos(tangent_offset, 0)

        self.start_tangent_line = QtWidgets.QGraphicsLineItem(parent=self)
        self.end_tangent_line = QtWidgets.QGraphicsLineItem(parent=self)
        self.start_tangent_line.setZValue(-1)
        self.end_tangent_line.setZValue(-1)

        self.start_tangent_visible = False
        self.selected = False

        self.update_tangent_lines()

        self.interpolation = interpolation
        self.start_tangent.hide()
        self.end_tangent.hide()
        self.start_tangent_line.hide()
        self.end_tangent_line.hide()

        self.set_unselected()

    def get_x_value(self):
        return self.x_value

    def get_y_value(self):
        return self.y_value

    def set_start_tangent_visibility(self, visible):
        self.start_tangent_visible = visible
        self.update_tangents_view()

    def update_tangent_lines(self):
        self.start_tangent_line.setLine(
            self.start_tangent.x(),
            self.start_tangent.y(),
            0,
            0,
        )
        self.end_tangent_line.setLine(
            0,
            0,
            self.end_tangent.x(),
            self.end_tangent.y()
        )

    def set_selected(self):
        self.selected = True

        pen = QtGui.QPen(
            QtGui.QColor(255, 255, 255)
        )
        brush = QtGui.QBrush(
            QtGui.QColor(255, 255, 255),
            QtCore.Qt.BrushStyle.SolidPattern
        )
        self.setPen(pen)
        self.setBrush(brush)

        self.update_tangents_view()

    def set_unselected(self):
        self.selected = False
        pen = QtGui.QPen(
            QtGui.QColor(255, 255, 255)
        )
        brush = QtGui.QBrush(
            QtGui.QColor(20, 20, 50),
            QtCore.Qt.BrushStyle.SolidPattern
        )
        self.setPen(pen)
        self.setBrush(brush)

        self.update_tangents_view()

    def set_interpolation(self, interpolation):
        self.interpolation = interpolation
        self.update_tangents_view()

    def update_tangents_view(self):
        if not self.selected:
            self.hide_start_tangent()
            self.hide_end_tangent()
            return
        if self.start_tangent_visible:
            self.show_start_tangent()
        else:
            self.hide_start_tangent()
        if self.interpolation == self.CUBIC:
            self.show_end_tangent()
        else:
            self.hide_end_tangent()

    def set_start_tangent_pos(self, pos):
        """
        :param int pos: new position in scene
        """
        # Convert position relative to the parent
        relative_pos = pos - self.scenePos()
        # Don't cross tangents on x otherwise curve can be twice on the same x-axis value
        if relative_pos.x() > 0:
            relative_pos.setX(0)
        self.start_tangent.setPos(relative_pos)
        self.end_tangent.setPos(-relative_pos)
        self.update_tangent_lines()

    def set_end_tangent_pos(self, pos):
        """
       :param int pos: new position in scene
       """
        # Convert position relative to the parent
        relative_pos = pos - self.scenePos()
        # Don't cross tangents on x otherwise curve can be twice on the same x-axis value
        if relative_pos.x() < 0:
            relative_pos.setX(0)
        self.start_tangent.setPos(-relative_pos)
        self.end_tangent.setPos(relative_pos)
        self.update_tangent_lines()

    def show_start_tangent(self):
        self.start_tangent.show()
        self.start_tangent_line.show()

    def show_end_tangent(self):
        self.end_tangent.show()
        self.end_tangent_line.show()

    def hide_start_tangent(self):
        self.start_tangent.hide()
        self.start_tangent_line.hide()

    def hide_end_tangent(self):
        self.end_tangent.hide()
        self.end_tangent_line.hide()


class CurveScene(QtWidgets.QGraphicsScene):
    def __init__(self, controller, parent=None):
        """
        View used to shape a curve in a graph by creating points and moving them around
        :param BaseCurveEditor controller: widget that controls the curve settings view, and the dcc commands
        :param QtWidgets.QWidget parent: parent widget
        """
        super().__init__(parent)

        self.controller = controller
        self.selected_points = []  # type: list[CurvePoint]
        self.selected_tangent = None # type: QtWidgets.QGraphicsItem # Selected tangent of a CurvePoint
        self.curve_item = None  # type: QtWidgets.QGraphicsPathItem #Curve that passes through all points in self.points
        self.selection_lines = None  # type: QtWidgets.QGraphicsPathItem # Cross lines to visualize selected point
        self.selection_square = None  # type: QtWidgets.QGraphicsRectItem # Square drawn when click and drag
        self.click_position = None  # type: QtCore.QPoint # Stores the position of the click when click dragging
        self.mouse_last_pos = None
        self.click_hold = False
        self.shift_key_pressed = False
        self.dirty = False  # True means that data has been changed and not yet sent to the controller
        self.zoom_value = 1.0  # To handle zooming in view
        self.offset = QtCore.QPointF(0, 0)  # To handle panning in view
        self.margin = 20
        self.interpolation = 0
        self.zoom_value = 1

        self.setSceneRect(QtCore.QRect(0, 0, 200, 200))

        self.points = []  # type: list[CurvePoint] # List to store the points on the curve
        self.grid_elements = []
        self.draw_grid()

    def draw_grid(self):
        """
        Draws the Ui elements that constitute the grid
        These elements are not updated later (maybe one day if we implement a zoom feature)
        """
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
        self.grid_elements.extend([path, zero_text, x_one_text, y_one_text])

    def remove_all_points(self):
        for point in self.points:
            self.removeItem(point)
        self.points = []

    def set_curve_data(self, data):
        self.remove_all_points()
        for point_data in data:
            pos = QtCore.QPoint(
                self.get_relative_x_to_real_x(point_data["x"]),
                self.get_relative_y_to_real_y(point_data["y"])
            )
            start_tangent_pos = QtCore.QPoint(
                self.get_relative_x_to_real_x(point_data["start_tangent_x"]),
                self.get_relative_y_to_real_y(point_data["start_tangent_y"])
            )
            end_tangent_pos = QtCore.QPoint(
                self.get_relative_x_to_real_x(point_data["end_tangent_x"]),
                self.get_relative_y_to_real_y(point_data["end_tangent_y"])
            )

            point = self.create_point_item(
                point_data["x"],
                point_data["y"],
                pos,
                start_tangent_pos,
                end_tangent_pos,
                interpolation=point_data["interpolation"]
            )

            point.update_tangent_lines()
            self.points.append(point)

        self.update_view()

    def get_curve_data(self):
        """
        Gets the curve data
        Returns a list of dict representing the points of the curve and their parameters
        :return: curve data
        :rtype: list[dict()]
        """
        curve_data = []
        for point in self.points:
            curve_data.append(
                {
                    "interpolation": point.interpolation,
                    "x": self.get_point_x_value(point),
                    "y": self.get_point_y_value(point),
                    "start_tangent_x": self.get_point_start_tangent_x(point),
                    "start_tangent_y": self.get_point_start_tangent_y(point),
                    "end_tangent_x": self.get_point_end_tangent_x(point),
                    "end_tangent_y": self.get_point_end_tangent_y(point)
                }
            )
        return curve_data

    def get_relative_x_to_real_x(self, x):
        return (x * (self.width() - self.margin * 2) + self.margin) * self.zoom_value + self.offset.x()

    def get_relative_y_to_real_y(self, y):
        return ((1 - y) * (self.height() - self.margin * 2) + self.margin) * self.zoom_value + self.offset.y()

    def get_point_x_value(self, point):
        """
        Gets the relative x value of the given point
        :param QtWidgets.QGraphicsItem point: point to get x value from
        :return: value
        :rtype: float
        """
        return float(point.x() - self.margin)/(self.width() - self.margin * 2)

    def get_point_y_value(self, point):
        """
        Gets the relative y value of the given point
        :param QtWidgets.QGraphicsItem point: point to get y value from
        :return:
        :rtype: float
        """
        return 1 - float(point.y() - self.margin)/(self.height() - self.margin * 2)

    def get_point_start_tangent_x(self, point):
        return float(point.start_tangent.scenePos().x() - self.margin)/(self.width() - self.margin * 2)

    def get_point_start_tangent_y(self, point):
        return 1 - float(point.start_tangent.scenePos().y() - self.margin) / (self.height() - self.margin * 2)

    def get_point_end_tangent_x(self, point):
        return float(point.end_tangent.scenePos().x() - self.margin)/(self.width() - self.margin * 2)

    def get_point_end_tangent_y(self, point):
        return 1 - float(point.end_tangent.scenePos().y() - self.margin) / (self.height() - self.margin * 2)

    def set_point_x_value(self, index, value):
        """
        Updates the x value of the given point in the view
        Updates its index with the new x value and sends the changes to the settings view
        :param int index: index of the point
        :param float value: x value
        """
        try:
            point = self.points[int(index)]
        except IndexError as e:
            print(e)
            return
        point.setX(value * (self.width() - 2 * self.margin) + self.margin)
        index = self.update_point_order(point)
        self.controller.update_settings_view(
            index,
            self.get_point_x_value(point),
            self.get_point_y_value(point),
            point.interpolation
        )
        self.update_view()

    def set_point_y_value(self, index, value):
        """
        Updates the y value of the given point in the view
        :param int index: index of the point
        :param float value: y value
        """
        try:
            point = self.points[int(index)]
        except IndexError as e:
            print(e)
            return
        point.setY((1 - value) * (self.height() - 2 * self.margin) + self.margin)
        self.update_view()

    def set_point_interpolation(self, interpolation):
        """
        Updates the interpolation of the given point in the view
        :param int interpolation: interpolation mode
        """
        if not self.selected_points:
            return
        for point in self.selected_points:
            point.set_interpolation(interpolation)

        self.update_view()
        self.controller.set_curve_data(self.get_curve_data())

    def select_point(self, index):
        """
        Updates the view to select the point in the view point of the given index
        Drawing of the selected point is done in mouseMoveEvent and mousePressEvent
        :param int index: index of the point to select
        """
        try:
            self.selected_points = [self.points[index]]
            self.update_view()
            x_value = self.get_point_x_value(self.get_active_point())
            y_value = self.get_point_y_value(self.get_active_point())
            self.controller.update_settings_view(index, x_value, y_value, self.points[index].interpolation)

        except IndexError as e:
            print(e)

    def select_points(self, points):
        """
        Select given points
        :param list[CurvePoint] points: points to select
        """
        self.selected_points = points
        self.draw_selected_points()

    def unselect_all_points(self):
        for point in self.points:
            point.set_unselected()

    def get_selected_point(self):
        """
        :return: selected points
        :rtype: list[CurvePoint]
        """
        return self.selected_points

    def get_active_point(self):
        """
        Gets the first selected point
        :return: active point
        :rtype: CurvePoint
        """
        if self.selected_points:
            return self.selected_points[0]

    def drawBackground(self, painter, rect):
        """
        Draws the QGraphicsScene background
        :param QtGui.QPainter painter: painter
        :param QtGui.QRect rect: rect of the widget
        """
        # Fill the background with the specified color
        painter.fillRect(rect, QtGui.QColor(60, 60, 60))

    def keyPressEvent(self, event):
        """
        Used to delete point selected points when delete key is pressed
        :param QtCore.QEvent event: event
        """
        if event.key() == QtCore.Qt.Key_Delete:
            if self.selected_points and (len(self.points) - len(self.selected_points) >= 2):
                for point in self.selected_points:
                    self.removeItem(point)
                    self.points.remove(point)
                self.selected_points = []
                self.update_view()
                self.controller.set_curve_data(self.get_curve_data())
        if event.key() == QtCore.Qt.Key_Shift:
            self.shift_key_pressed = True

    def keyReleaseEvent(self, event):
        if event.key() == QtCore.Qt.Key_Shift:
            self.shift_key_pressed = False

    def wheelEvent(self, event):
        """
        Handles zooming
        :param event: :param QtCore.QEvent event: event
        """
        if event.delta() > 0:
            self.zoom(1.1, event.scenePos())

        elif event.delta() < 0:
            self.zoom(0.9, event.scenePos())

        #self.zoom()
        super().wheelEvent(event)

    def pan(self):
        pass

    def zoom(self, zoom_value, point_interest):

        point_interest = QtCore.QPoint(point_interest.x(), point_interest.y())
        self.zoom_value *= zoom_value
        print(self.zoom_value)
        for point in self.points:
            point_pos = point.pos()
            interest_to_pos = point_pos - point_interest
            zoomed_vector = interest_to_pos * zoom_value
            offset_vector = zoomed_vector - interest_to_pos
            new_pos = point_pos + offset_vector
            point.setPos(new_pos)

        center_pos = QtCore.QPoint(self.width()/2, self.height()/2)
        print(center_pos)
        print(point_interest)
        if zoom_value <= 1:
            offset = QtCore.QPoint(
                (center_pos.x() - point_interest.x()) * self.zoom_value,
                (center_pos.y() - point_interest.y()) * self.zoom_value
            )
        else:
            offset = QtCore.QPoint(
                (point_interest.x() - center_pos.x()) * self.zoom_value,
                (point_interest.y() - center_pos.y()) * self.zoom_value
            )
        self.offset += offset
        print(self.offset)
        #self.update_points_positions()
        self.update_view()


    def update_points_positions(self):
        for point in self.points:
            x_value = point.get_x_value()
            y_value = point.get_y_value()
            new_pos = QtCore.QPoint(self.get_relative_x_to_real_x(x_value), self.get_relative_y_to_real_y(y_value))
            point.setPos(new_pos)

    def mousePressEvent(self, event):
        """
        Only affects left click for now
        Creates a point if the click is near the curve path
        If a point is under the mouse when clicking, selects it
        If nothing is under the mouse, creates a selection square (that will be updated in mouseMoveEvent)
        Also updates the settings view with the active point (if there's one)
        :param QtCore.QEvent event: event
        """
        if event.button() == QtCore.Qt.LeftButton:
            self.click_position = event.scenePos()
            self.mouse_last_pos = QtCore.QPoint(event.scenePos().x(), event.scenePos().y())
            self.click_hold = True

            # Check if click collides with the curve
            collision_rect = self.addRect(
                event.scenePos().x() - 5,
                event.scenePos().y() - 5,
                10,
                10,
                pen=QtGui.QPen(QtCore.Qt.PenStyle.NoPen)
            )

            if self.selected_points and len(self.selected_points) == 1:
                point = self.get_active_point()
                if point.start_tangent.isUnderMouse():
                    self.selected_tangent = point.start_tangent
                    return
                elif point.end_tangent.isUnderMouse():
                    self.selected_tangent = point.end_tangent
                    return
            if self.curve_item and collision_rect.collidesWithItem(self.curve_item):
                # Check if point exists at position
                point_item = None
                for point in self.points:
                    if point.isUnderMouse():

                        point_item = point
                        if point_item not in self.selected_points:
                            if self.shift_key_pressed:
                                self.selected_points.append(point)
                            else:
                                self.selected_points = [point]
                        self.draw_selected_points()
                        break

                if not point_item:
                    # Create a new point item at the mouse position
                    point_position = event.scenePos()
                    x_value = self.get_relative_x_to_real_x(point_position.x())
                    y_value = self.get_relative_y_to_real_y(point_position.y())
                    point_item = self.create_point_item(x_value, y_value, point_position)
                    point_index = self.get_point_index_from_pos(point_item)
                    self.points.insert(point_index, point_item)
                    self.selected_points = [point_item]

                    self.dirty = True
                    # Redraw the curve
                    self.update_view()

            else:
                if not self.shift_key_pressed:
                    # Unselect points
                    self.selected_points = []
                # Create a selection square

                if self.selection_square:
                    self.removeItem(self.selection_square)
                self.selection_square = self.addRect(
                    event.scenePos().x(),
                    event.scenePos().y(),
                    1,
                    1,
                    pen=QtGui.QPen(QtCore.Qt.PenStyle.DashLine)
                )
                self.update_view()

            self.removeItem(collision_rect)
            if self.get_active_point():
                index = self.get_point_index_from_pos(self.get_active_point())
                x_value = self.get_point_x_value(self.get_active_point())
                y_value = self.get_point_y_value(self.get_active_point())
                self.controller.update_settings_view(index, x_value, y_value, self.get_active_point().interpolation)

    def mouseMoveEvent(self, event):
        """
        Updates the scene view and sends the new info to the settings view
        Updates the point position when selected points are dragged
        Updates the selection square when click and drag with no selection
        :param QtCore.QEvent event: event
        """

        if event.buttons() == QtCore.Qt.LeftButton:
            if self.get_active_point() and self.selected_tangent:
                point = self.get_active_point()
                if point.start_tangent is self.selected_tangent:
                    point.set_start_tangent_pos(event.scenePos())
                    self.dirty = True
                elif point.end_tangent is self.selected_tangent:
                    point.set_end_tangent_pos(event.scenePos())
                    self.dirty = True
                self.update_view()
                return
            if not self.dirty:
                for point in self.selected_points:
                    if point.isUnderMouse():
                        self.dirty = True
                        break
            if self.dirty:
                for point in self.selected_points:
                    # Move the point item when dragging
                    offset = event.scenePos() - self.mouse_last_pos
                    point_position = point.scenePos() + offset
                    if point_position.x() > self.width() - self.margin:
                        point_position.setX(self.width() - self.margin)
                    if point_position.x() < self.margin:
                        point_position.setX(self.margin)
                    if point_position.y() > self.height() - self.margin:
                        point_position.setY(self.height() - self.margin)
                    if point_position.y() < self.margin:
                        point_position.setY(self.margin)
                    point.setPos(point_position)

                    index = self.update_point_order(point)

                    # Send info to controller
                    x_value = self.get_point_x_value(point)
                    y_value = self.get_point_y_value(point)
                    self.controller.update_settings_view(index, x_value, y_value, point.interpolation)

            if self.selection_square:
                # Update selection square
                new_rect = self.selection_square.rect()
                pos = event.scenePos()
                x_pos = pos.x()
                y_pos = pos.y()
                if (
                        self.click_position.x() < x_pos and
                        self.click_position.y() < y_pos):
                    new_rect.setBottomRight(pos)
                elif(
                        self.click_position.x() < x_pos and
                        self.click_position.y() > y_pos):
                    new_rect.setTopRight(pos)
                elif(
                        self.click_position.x() > x_pos and
                        self.click_position.y() > y_pos):
                    new_rect.setTopLeft(pos)
                elif(
                        self.click_position.x() > x_pos and
                        self.click_position.y() < y_pos):
                    new_rect.setBottomLeft(pos)

                self.selection_square.setRect(new_rect)
            self.mouse_last_pos = event.scenePos()
            print(event.scenePos())

        if event.buttons() == QtCore.Qt.MiddleButton:
            print(self.mouse_last_pos)
            print(event.scenePos())
            self.offset += (self.mouse_last_pos - event.scenePos())
            self.mouse_last_pos = event.scenePos()
        # Redraw the curve
        self.update_view()

    def mouseReleaseEvent(self, event):
        """
        Used to send data to dcc via controller's functions when scene is dirty
        Also if there's a selection square, select the points contained inside and removes it from view
        :param QtCore.QEvent event: event
        """

        to_select = []
        if self.selection_square:
            for point in self.points:
                if self.selection_square.contains(point.pos()):
                    to_select.append(point)
            self.removeItem(self.selection_square)
            self.selection_square = None
            if self.shift_key_pressed:
                for point in to_select:
                    if point in self.selected_points:
                        continue
                    self.selected_points.append(point)
            else:
                self.selected_points = to_select

        if self.dirty:
            if self.selected_points:
                curve_data = self.get_curve_data()
                self.controller.set_curve_data(curve_data)
                self.dirty = False
        self.selected_tangent = None
        self.click_hold = False
        self.draw_selected_points()

    def update_point_order(self, point):
        """
        Updates the point order of the given point based on his x position regarding the other points
        :param point: point to update order
        :return: new index of point
        """
        self.points.remove(point)
        index = self.get_point_index_from_pos(point)
        if index > len(self.points):
            self.points.append(point)
        else:
            self.points.insert(index, point)
        return index

    def get_point_index_from_pos(self, point):
        """
        Gets the point index of the given point by comparing its x value to the other points in the self.points list
        :param CurvePoint point: point to get point index from pos
        :return: point index
        :rtype: int
        """
        compare_list = self.points[:]
        if point in compare_list:
            compare_list.remove(point)
        x_pos = point.x()
        index = 0
        for index, point in enumerate(compare_list):
            point_x_pos = point.x()

            if x_pos < point_x_pos:
                break
        if index == len(compare_list) - 1 and compare_list[index].x() < x_pos:
            index = len(compare_list)
        return index

    def create_point_item(self, x_value, y_value, position, start_tangent_pos=None, end_tangent_pos=None, interpolation=None):
        """
        Creates a CurvePoint at the given position
        :param QtCore.QPoint position: position of the point
        :return: created point
        :rtype: CurvePoint
        """
        if not interpolation:
            interpolation = self.controller.get_interpolation()
        curve_point_item = CurvePoint(
            x_value,
            y_value,
            10,
            10,
            interpolation
        )

        self.addItem(curve_point_item)
        self.update()

        curve_point_item.setPos(position)
        if start_tangent_pos:
            curve_point_item.start_tangent.setPos(QtCore.QPoint(start_tangent_pos) - curve_point_item.scenePos().toPoint())
        if end_tangent_pos:
            curve_point_item.end_tangent.setPos(QtCore.QPoint(end_tangent_pos) - curve_point_item.scenePos().toPoint())

        return curve_point_item

    def update_view(self):
        """
        Only affects view
        Updates drawing of the curve based on the list of points in self.points
        Also updates drawing of selected point
        """
        self.update_tangents_visibility()
        self.draw_curve()
        self.draw_selected_points()

    def update_tangents_visibility(self):
        for i in range(len(self.points) - 1):
            point = self.points[i]
            next_point = self.points[i+1]
            if point.interpolation == CurvePoint.CUBIC:
                next_point.set_start_tangent_visibility(True)
            else:
                next_point.set_start_tangent_visibility(False)

    def draw_curve(self):
        """
        Only updates view
        Updates drawing of the curve based on the list of points in self.points
        """
        if len(self.points) < 2:
            return

        # Create a painter path and add Bezier curves between points
        path = QtGui.QPainterPath()
        path.moveTo(self.points[0].scenePos())

        for i in range(len(self.points) - 1):
            point = self.points[i]
            next_point = self.points[i+1]
            if point.interpolation == CurvePoint.CUBIC:
                end_pos = next_point.scenePos()
                start_tangent_pos = point.end_tangent.scenePos()
                end_tangent_pos = next_point.start_tangent.scenePos()

                # Make sure the curve is not going backwards on x
                if start_tangent_pos.x() > end_pos.x():
                    start_tangent_pos = QtCore.QPoint(end_pos.x(), start_tangent_pos.y())
                if end_tangent_pos.x() < point.scenePos().x():
                    end_tangent_pos = QtCore.QPoint(point.scenePos().x(), end_tangent_pos.y())

                path.cubicTo(start_tangent_pos, end_tangent_pos, end_pos)
            elif point.interpolation == CurvePoint.LINEAR:
                path.lineTo(next_point.scenePos())
            elif point.interpolation == CurvePoint.CONSTANT:
                path.lineTo(next_point.scenePos().x(), point.scenePos().y())
                path.lineTo(next_point.scenePos())

        # Create a curve item and set its path
        if self.curve_item is None:
            self.curve_item = QtWidgets.QGraphicsPathItem(path)
            self.curve_item.setPen(QtGui.QPen(QtGui.QColor(biomes_css.HIGHLIGHT_COLOR), 2))
            self.curve_item.setZValue(-1)  # To be behind the points
            self.addItem(self.curve_item)
        else:
            self.curve_item.setPath(path)

    def draw_selected_points(self):
        """
        Only affects view
        Draws additional gui for selected points
        """
        if self.selection_lines:
            self.removeItem(self.selection_lines)
        if not self.selected_points:
            self.unselect_all_points()
            if self.selection_lines:
                self.removeItem(self.selection_lines)
            return
        if len(self.selected_points) == 1:
            path = QtGui.QPainterPath()
            path.moveTo(self.get_active_point().x(), 0)
            path.lineTo(self.get_active_point().x(), self.height())
            path.moveTo(0, self.get_active_point().y())
            path.lineTo(self.width(), self.get_active_point().y())
            pen = QtGui.QPen(QtCore.Qt.PenStyle.DashLine)
            self.selection_lines = self.addPath(path, pen)

        self.unselect_all_points()
        for point in self.selected_points:
            point.set_selected()


class CurveSettings(SettingsWidget):
    """
    Visual representation of parameters of a point
    Selecting a point in the CurveScene will update these parameters
    Changing these parameters will affect the CurveScene view
    """
    def __init__(self, controller):
        super().__init__(None, None)
        self.controller = controller
        self.selected_point = self.add_float("Selected point", decimals=0)
        self.x_value = self.add_float("X")
        self.y_value = self.add_float("Y")
        self.interpolation = self.add_combo_box("Interpolation")
        self.interpolation.addItems(["Constant", "Linear", "Bezier"])
        self.interpolation.setCurrentIndex(1)

        self.selected_point.textChanged.connect(self._on_selected_point_changed)
        self.x_value.editingFinished.connect(self._on_x_value_changed)
        self.y_value.editingFinished.connect(self._on_y_value_changed)
        self.interpolation.currentTextChanged.connect(self._on_interpolation_changed)

    def update_view(self, index, x_value, y_value, interpolation):
        self.selected_point.blockSignals(True)
        self.x_value.blockSignals(True)
        self.y_value.blockSignals(True)
        self.interpolation.blockSignals(True)

        self.selected_point.setText(index)
        self.x_value.setText("{:.2f}".format(x_value))
        self.y_value.setText("{:.2f}".format(y_value))
        self.interpolation.setCurrentIndex(interpolation)

        self.selected_point.blockSignals(False)
        self.x_value.blockSignals(False)
        self.y_value.blockSignals(False)
        self.interpolation.blockSignals(False)

    def _on_selected_point_changed(self):
        self.controller.select_point(int(self.selected_point.text()))

    def _on_x_value_changed(self):
        self.controller.set_curve_view_point_x_value(int(self.selected_point.text()), self.x_value.text())
        self.controller.on_x_value_changed(int(self.selected_point.text()), self.x_value.text())

    def _on_y_value_changed(self):
        self.controller.set_curve_view_point_y_value(int(self.selected_point.text()), self.y_value.text())
        self.controller.on_y_value_changed(int(self.selected_point.text()), self.y_value.text())

    def _on_interpolation_changed(self):
        self.controller.set_curve_view_interpolation(
            self.interpolation.currentIndex(),
        )


class BaseCurveEditor(QtWidgets.QWidget):
    
    def __init__(self, controller=None, main_window=None, parent=None, flags=QtCore.Qt.Dialog):
        """
        Widget containing a graphical representation of a curve and its points, and settings to control/visualize
        the parameters of the curve's points
        Override on_x_value_changed, on_y_value_changed, set_curve_data to send data of this curve
        to the dcc
        :param biomes.controller.maya.maya_controller.MayaController controller: controller
        :param QtWidgets.QWidget main_window: main_window
        :param QtWidgets.QWidget parent: parent widget
        :param flags: flags
        """
        super().__init__(parent, flags)
        self.controller = controller
        self.main_window = main_window
        self.view = QtWidgets.QGraphicsView(parent=self)
        self.view.setVerticalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.view.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)

        self.view.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        self.curve_settings = CurveSettings(self)
        self.curve_scene = CurveScene(controller=self)

        self.view.setScene(self.curve_scene)
        self.view.setSceneRect(self.curve_scene.sceneRect())
        self.view.setRenderHint(QtGui.QPainter.Antialiasing)

        self.setLayout(QtWidgets.QVBoxLayout())
        self.curve_presets = CurvePresets(self)
        tool_bar = QtWidgets.QToolBar()
        tool_bar.addWidget(self.curve_presets)
        self.curve_presets.linear_triggered()
        self.layout().addWidget(tool_bar)
        self.layout().addWidget(self.view)
        self.layout().addWidget(self.curve_settings)

    def update_settings_view(self, index, x_value, y_value, interpolation):
        self.curve_settings.update_view(index, x_value, y_value, interpolation)

    def load_linear_preset(self):
        preset_data = [
            {
                'interpolation': 1, 'x': 0.0, 'y': 0.0,
                'start_tangent_x': -0.3125, 'start_tangent_y': 0.0,
                'end_tangent_x': 0.3125, 'end_tangent_y': 0.0
            },
            {
                'interpolation': 1, 'x': 1.0, 'y': 1.0,
                'start_tangent_x': 0.6875, 'start_tangent_y': 1.0,
                'end_tangent_x': 1.3125, 'end_tangent_y': 1.0
            }
        ]
        self.curve_scene.set_curve_data(preset_data)
        self.set_curve_data(preset_data)

    def load_inverse_linear_preset(self):
        preset_data = [
            {'interpolation': 1, 'x': 0.0, 'y': 1.0,
             'start_tangent_x': -0.3125, 'start_tangent_y': 1.0,
             'end_tangent_x': 0.3125, 'end_tangent_y': 1.0
             },
            {'interpolation': 1, 'x': 1.0, 'y': 0.0,
             'start_tangent_x': 0.6875, 'start_tangent_y': 0.0,
             'end_tangent_x': 1.3125, 'end_tangent_y': 0.0
             }
        ]
        self.curve_scene.set_curve_data(preset_data)
        self.set_curve_data(preset_data)

    def load_exponential_preset(self):
        preset_data = [
            {
                'interpolation': 2, 'x': 0.0, 'y': 0.0,
                'start_tangent_x': -0.3125, 'start_tangent_y': 0.0,
                'end_tangent_x': 0.3125, 'end_tangent_y': 0.0
            },
            {
                'interpolation': 2, 'x': 0.75, 'y': 0.25,
                'start_tangent_x': 0.575, 'start_tangent_y': 0.1,
                'end_tangent_x': 0.925, 'end_tangent_y': 0.4
            },
            {
                'interpolation': 2, 'x': 1.0, 'y': 1.0,
                'start_tangent_x': 1.0, 'start_tangent_y': 0.68125,
                'end_tangent_x': 1.0, 'end_tangent_y': 1.31875
            }
        ]
        self.curve_scene.set_curve_data(preset_data)
        self.set_curve_data(preset_data)

    def load_inverse_exponential_preset(self):
        preset_data = [
            {
                'interpolation': 2, 'x': 0.0, 'y': 0.0,
                'start_tangent_x': 0.0, 'start_tangent_y': -0.4125,
                'end_tangent_x': 0.0, 'end_tangent_y': 0.4125
            },
            {
                'interpolation': 2, 'x': 0.25, 'y': 0.75,
                'start_tangent_x': 0.0875, 'start_tangent_y': 0.58125,
                'end_tangent_x': 0.4125, 'end_tangent_y': 0.91875
             },
            {
                'interpolation': 2, 'x': 1.0, 'y': 1.0,
                'start_tangent_x': 0.70625, 'start_tangent_y': 1.0125,
                'end_tangent_x': 1.29375, 'end_tangent_y': 0.9875
             }
        ]

        self.curve_scene.set_curve_data(preset_data)
        self.set_curve_data(preset_data)

    def load_bell_preset(self):
        preset_data = [
            {
                'interpolation': 2, 'x': 0.0, 'y': 0.0,
                'start_tangent_x': -0.3125, 'start_tangent_y': 0.0,
                'end_tangent_x': 0.3125, 'end_tangent_y': 0.0
            },
            {
                'interpolation': 2, 'x': 0.5, 'y': 1.0,
                'start_tangent_x': 0.1875, 'start_tangent_y': 1.0,
                'end_tangent_x': 0.8125, 'end_tangent_y': 1.0
             },
            {
                'interpolation': 1, 'x': 1.0, 'y': 0.0,
                'start_tangent_x': 0.6875, 'start_tangent_y': 0.0,
                'end_tangent_x': 1.3125, 'end_tangent_y': 0.0
            }
        ]
        self.curve_scene.set_curve_data(preset_data)
        self.set_curve_data(preset_data)

    def select_point(self, index):
        self.curve_scene.select_point(index)

    def get_interpolation(self):
        return self.curve_settings.interpolation.currentIndex()

    def set_curve_view_interpolation(self, interpolation):
        """
        Sets the interpolation selected points in the CurveScene
        :param int interpolation: interpolation mode
        """
        self.curve_scene.set_point_interpolation(interpolation)

    def set_curve_view_point_x_value(self, index, value):
        """
        Used by the CurveSettings to update view when x value is changed
        :param int index: index of the point
        :param float value: x value
        """
        self.curve_scene.set_point_x_value(index, value)

    def set_curve_view_point_y_value(self, index, value):
        """
        Used by the CurveSettings to update view when y value is changed
        :param int index: index of the point
        :param float value: y value
        """
        self.curve_scene.set_point_y_value(index, value)

    def update_view(self, data):
        self.curve_scene.set_curve_data(data)

    def set_curve_data(self, data):
        """
        Override this to set the curve data in the dcc
        Data is a list of dicts, representing points of the curve and their attributes
        Triggered when the curve is edited in the CurveScene
        :param list[dict] data: data of curve
        """

    def on_x_value_changed(self, index, value):
        """
        Override this to set the x value of a point in the dcc
        Triggered when the x value is changed in the settings
        :param int index: index of the point
        :param float value: x value
        """

    def on_y_value_changed(self, index, value):
        """
        Override this to set the y value of a point in the dcc
        Triggered when the y value is changed in the settings
        :param int index: index of point
        :param float value: y value
        """


if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    curve_editor = BaseCurveEditor()
    curve_editor.show()
    app.exec_()
