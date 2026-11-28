from PyQt6.QtCore import Qt
from PyQt6.QtGui import QBrush, QColor, QPen
from figure import Figure


class CLine(Figure):
    def __init__(self, x, y, w, h, color):
        super().__init__(x, y, w, h, color)

    def draw(self, painter):
        color = Qt.GlobalColor.red if self.isSelect() else self.getColor()
        width = 5 if self.isSelect() else 1
        pen = QPen(color, width)
        painter.setPen(pen)
        painter.drawLine(self._x, self._y, self._x + self._w, self._y + self._h)

    def contain(self, point):
        left, top, right, bottom = self.bounds()
        if point.x() < left or point.x() > right or point.y() < top or point.y() > bottom:
            return False
        cross = self._h * (point.x() - self._x) - self._w * (point.y() - self._y)
        return cross * cross <= 25 * (self._w * self._w + self._h * self._h)