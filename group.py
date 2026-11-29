from figure import Figure

class Group(Figure):
    def __init__(self, figures):
        super().__init__(0,0,0,0, None)
        self._figures = figures

    def draw(self, painter):
        for figure in self._figures:
            figure.draw(painter)

    def bounds(self):
        left, top, right, bottom = self._figures[0].bounds()

        for figure in self._figures[1:]:
            figure_left, figure_top, figure_right, figure_bottom = figure.bounds()
            left = min(left, figure_left)
            top = min(top, figure_top)
            right = max(right, figure_right)
            bottom = max(bottom, figure_bottom)

        return left, top, right, bottom

    def setSelect(self, selected):
        super().setSelect(selected)
        for figure in self._figures:
            figure.setSelect(selected)

    def moveBy(self, dx, dy, width, height):
        left, top, right, bottom = self.bounds()
        left += dx
        right += dx
        top += dy
        bottom += dy
        if left < 0 or top < 0 or right > width or bottom > height:
            return
        for figure in self._figures:
            figure.moveBy(dx, dy, width, height)

    def getFigures(self):
        return self._figures

    def toDict(self):
        figures = []
        for figure in self._figures:
            figures.append(figure.toDict())
        return {"type": "Group", "figures": figures}