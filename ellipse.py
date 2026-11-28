from PyQt6.QtCore import Qt
from PyQt6.QtGui import QBrush, QColor, QPen
from figure import Figure


class CEllipse(Figure):
    def __init__(self, x, y, w, h, color):
        super().__init__(x, y, w, h, color)

    def draw(self, painter):
        color = Qt.GlobalColor.red if self.isSelect() else Qt.GlobalColor.black
        width = 5 if self.isSelect() else 1
        pen = QPen(color, width)
        painter.setPen(pen)
        painter.setBrush(QBrush(QColor(self.getColor())))
        painter.drawEllipse(self._x, self._y, self._w, self._h)

    def contain(self, point):
        ch = self._x + self._w // 2
        cv = self._y + self._h // 2
        dx = point.x() - ch
        dy = point.y() - cv
        return (dx / (self._w // 2))**2 + (dy / (self._h // 2))**2 <= 1

class CCircle(CEllipse):
    def __init__(self, x, y, w, h, color):
        super().__init__(x, y, w, w, color)

    def resizeBy(self, dw, dh, aW, aH):
        d = dw + dh
        return super().resizeBy(d, d, aW, aH)