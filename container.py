from figure import Figure


class Container:
    def __init__(self):
        self.__data: list[Figure] = []

    def getCount(self):
        return len(self.__data)

    def getFigure(self, index):
        return self.__data[index]

    def addFigure(self, figure):
        self.__data.append(figure)

    def removeFigure(self, index):
        if index < 0 or index >= self.getCount():
            return
        del self.__data[index]

    def clear(self):
        self.__data.clear()