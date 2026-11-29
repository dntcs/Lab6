from abc import ABC, abstractmethod
from PyQt6.QtGui import QColor


class Figure(ABC):
    def __init__(self, x, y, w, h, color):
        self._x = x
        self._y = y
        self._w = w
        self._h = h
        self._color = color
        self._selected = False

    @abstractmethod
    def draw(self, painter):
        pass

    def contain(self, point):
        left, top, right, bottom = self.bounds()
        if point.x() >= left and point.x() <= right and point.y() >= top and point.y() <= bottom:
            return True
        else:
            return False

    def setSelect(self, flag):
        self._selected = flag

    def isSelect(self):
        return self._selected

    def bounds(self):
        return self._x, self._y, self._x + self._w, self._y + self._h

    def fitsIn(self, aW, aH):
        if self._x >= 0 and self._y >= 0 and self._x + self._w <= aW and self._y + self._h <= aH:
            return True
        else:
            return False

    def moveBy(self, dx, dy, aW, aH):
        old_x = self._x
        old_y = self._y
        self._x += dx
        self._y += dy
        if self.fitsIn(aW, aH):
            return True
        else:
            self._x = old_x
            self._y = old_y
            return False

    def resizeBy(self, dw, dh, aW, aH):
        old_w = self._w
        old_h = self._h
        self._w += dw
        self._h += dh
        if self.fitsIn(aW, aH) and self._w >= 5 and self._h >=5:
            return True
        else:
            self._w = old_w
            self._h = old_h
            return False

    def setColor(self, color):
        self._color = color

    def getColor(self):
        return self._color

    def toDict(self):
        return {"type": type(self).__name__, "x": self._x, "y": self._y, "w": self._w, "h": self._h, "color": self._color.name()}

    @classmethod
    def fromDict(cls, record):
        x = record["x"]
        y = record["y"]
        w = record["w"]
        h = record["h"]
        color = QColor(record["color"])
        return cls(x, y, w, h, color)