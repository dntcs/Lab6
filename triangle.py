from PyQt6.QtCore import Qt, QPoint
from PyQt6.QtGui import QBrush, QColor, QPen
from figure import Figure


class CTriangle(Figure):
    def __init__(self, x, y, w, h, color):
        super().__init__(x, y, w, h, color)

    def draw(self, painter):
        color = Qt.GlobalColor.red if self.isSelect() else Qt.GlobalColor.black
        width = 5 if self.isSelect() else 1
        pen = QPen(color, width)
        p1 = QPoint(self._x + self._w // 2, self._y)
        p2 = QPoint(self._x, self._y + self._h)
        p3 = QPoint(self._x + self._w, self._y + self._h)
        painter.setPen(pen)
        painter.setBrush(QBrush(QColor(self.getColor())))
        painter.drawPolygon(p1, p2, p3)

    def contain(self, point):
        top = self._y
        bottom = self._y + self._h
        if point.y() < top or point.y() > bottom:
            return False
        cv = self._x + self._w // 2
        d = (point.y() - top) / self._h # коэфф насколько мы спустились вниз
        hw = (self._w / 2) * d
        return abs(point.x() - cv) <= hw
