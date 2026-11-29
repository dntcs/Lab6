from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter, QColor
from PyQt6.QtWidgets import QSizePolicy, QWidget
from ellipse import CEllipse
from ellipse import CCircle
from rect import CRect
from rect import CSquare
from triangle import CTriangle
from line import CLine
from container import Container
from group import Group
import json


class PaintBox(QWidget):
    # SIZE = 50
    WIDTH = 70
    HEIGHT = 45
    STEP = 5

    def __init__(self, parent=None):
        super().__init__(parent)
        self.__current = CCircle
        self.__color = QColor("green")
        self.__container = Container()
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setMinimumSize(300, 300)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        for i in range(self.__container.getCount()):
            self.__container.getFigure(i).draw(painter)
        painter.end()

    def mousePressEvent(self, event):
        if event.button() != Qt.MouseButton.LeftButton:
            return

        point = event.position().toPoint()
        clicked_figures = []
        for i in range(self.__container.getCount() - 1, -1, -1):
            if self.__container.getFigure(i).contain(point):
                clicked_figures.append(i)
                break

        ctrl = bool(event.modifiers() & Qt.KeyboardModifier.ControlModifier)

        if clicked_figures:
            if ctrl:
                for click_index in clicked_figures:
                    figure = self.__container.getFigure(click_index)
                    figure.setSelect(not figure.isSelect())
            else:
                select_flag = False
                for click_index in clicked_figures:
                    if self.__container.getFigure(click_index).isSelect():
                        select_flag = True
                        break

                if not select_flag:
                    for i in range(self.__container.getCount()):
                        self.__container.getFigure(i).setSelect(False)
                    for click_index in clicked_figures:
                        self.__container.getFigure(click_index).setSelect(True)
        else:
            for i in range(self.__container.getCount()):
                self.__container.getFigure(i).setSelect(False)
            self.__container.addFigure(self.__current(point.x() - self.WIDTH // 2, point.y() - self.HEIGHT // 2, self.WIDTH, self.HEIGHT, self.__color))
        self.update()

    def keyPressEvent(self, event):
        key = event.key()
        dx = 0
        dy = 0
        shift = bool(event.modifiers() & Qt.KeyboardModifier.ShiftModifier)
        ctrl = bool(event.modifiers() & Qt.KeyboardModifier.ControlModifier)

        if ctrl and key == Qt.Key.Key_G:
            if shift:
                self.ungroupSelected()
            else:
                self.groupSelected()
            return
        
        if key == Qt.Key.Key_Delete:
            for i in range(self.__container.getCount() - 1, -1, -1):
                if self.__container.getFigure(i).isSelect():
                    self.__container.removeFigure(i)
            self.update()
            return
        elif event.key() == Qt.Key.Key_Left:
            dx = -self.STEP
            dy = 0
        elif event.key() == Qt.Key.Key_Right:
            dx = self.STEP
            dy = 0
        elif event.key() == Qt.Key.Key_Up:
            dx = 0
            dy = -self.STEP
        elif event.key() == Qt.Key.Key_Down:
            dx = 0
            dy = self.STEP
        else:
            super().keyPressEvent(event)
            return
        for i in range(self.__container.getCount() - 1, -1, -1):
            if self.__container.getFigure(i).isSelect():
                if shift:
                    self.__container.getFigure(i).resizeBy(dx, dy, self.width(), self.height())
                else:
                    self.__container.getFigure(i).moveBy(dx, dy, self.width(), self.height())
        self.update()

    def setFigureClass(self, classFigure):
        self.__current = classFigure

    def applyColor(self, color):
        for i in range(self.__container.getCount() -1, -1, -1):
            if self.__container.getFigure(i).isSelect():
                self.__container.getFigure(i).setColor(color)
        self.__color = color
        self.update()

    def groupSelected(self):
        arr = []
        for i in range(self.__container.getCount()):
            if self.__container.getFigure(i).isSelect():
                arr.append(i)
        if len(arr) < 2:
            return
        figures = []
        for i in arr:
            figures.append(self.__container.getFigure(i))
        group = Group(figures)
        for i in reversed(arr):
            self.__container.removeFigure(i)
        self.__container.addFigure(group)
        group.setSelect(True)
        self.update()

    def ungroupSelected(self):
        group_indices = []
        for i in range(self.__container.getCount()):
            figure = self.__container.getFigure(i)
            if figure.isSelect() and isinstance(figure, Group):
                group_indices.append(i)
        for i in reversed(group_indices):
            group = self.__container.getFigure(i)
            figures = group.getFigures()
            group.setSelect(False)
            self.__container.removeFigure(i)
            for figure in figures:
                self.__container.addFigure(figure)
        self.update()

    def loadFromFile(self, filename):
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
        new_container = Container()
        for record in data:
            figure = self.createFigure(record)
            new_container.addFigure(figure)
        self.__container = new_container
        self.update()

    def createFigure(self, record):
        figure_type = record["type"]
        if figure_type == "Group":
            figures = []
            for child_record in record["figures"]:
                figures.append(self.createFigure(child_record))
            return Group(figures)
        classes = {
            "CCircle": CCircle,
            "CEllipse": CEllipse,
            "CRect": CRect,
            "CSquare": CSquare,
            "CTriangle": CTriangle,
            "CLine": CLine,
        }
        figure_class = classes[figure_type]
        return figure_class.fromDict(record)

    def saveToFile(self, filename):
        figures = []
        for i in range(self.__container.getCount()):
            figure = self.__container.getFigure(i)
            figures.append(figure.toDict())
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(figures, file, ensure_ascii=False, indent=4)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.update()
