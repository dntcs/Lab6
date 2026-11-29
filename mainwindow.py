from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QColorDialog, QFileDialog, QMessageBox
from paintbox import PaintBox
from PyQt6.QtGui import QAction
from ellipse import CEllipse
from ellipse import CCircle
from rect import CRect
from rect import CSquare
from triangle import CTriangle
from line import CLine


class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        form_path = Path(__file__).with_name("mainwindow.ui")
        uic.loadUi(str(form_path), self)
        self.__paint = PaintBox(self)
        self.setCentralWidget(self.__paint)
        self.resize(500, 500)
        self.__paint.setFocus()
        menu = self.menuBar().addMenu("Фигура")
        toolbar = self.addToolBar("Фигуры")

        actEllipse = QAction("Эллипс", self)
        menu.addAction(actEllipse)
        toolbar.addAction(actEllipse)
        actEllipse.triggered.connect(self.onEllipse)

        actCircle = QAction("Круг", self)
        menu.addAction(actCircle)
        toolbar.addAction(actCircle)
        actCircle.triggered.connect(self.onCircle)

        actRect = QAction("Прямоугольник", self)
        menu.addAction(actRect)
        toolbar.addAction(actRect)
        actRect.triggered.connect(self.onRect)

        actSquare = QAction("Квадрат", self)
        menu.addAction(actSquare)
        toolbar.addAction(actSquare)
        actSquare.triggered.connect(self.onSquare)

        actTriangle = QAction("Треугольник", self)
        menu.addAction(actTriangle)
        toolbar.addAction(actTriangle)
        actTriangle.triggered.connect(self.onTriangle)

        actLine = QAction("Линия", self)
        menu.addAction(actLine)
        toolbar.addAction(actLine)
        actLine.triggered.connect(self.onLine)

        actColor = QAction("Цвет", self)
        menu.addAction(actColor)
        toolbar.addAction(actColor)
        actColor.triggered.connect(self.onColor)

        fileMenu = self.menuBar().addMenu("Файл")
        actSave = QAction("Сохранить", self)
        fileMenu.addAction(actSave)
        actSave.triggered.connect(self.onSave)
        
        actOpen = QAction("Открыть холст", self)
        fileMenu.addAction(actOpen)
        actOpen.triggered.connect(self.onOpen)

    def onEllipse(self):
        self.__paint.setFigureClass(CEllipse)
    def onCircle(self):
        self.__paint.setFigureClass(CCircle)
    def onRect(self):
        self.__paint.setFigureClass(CRect)
    def onSquare(self):
        self.__paint.setFigureClass(CSquare)
    def onTriangle(self):
        self.__paint.setFigureClass(CTriangle)
    def onLine(self):
        self.__paint.setFigureClass(CLine)
    def onColor(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.__paint.applyColor(color)

    def onSave(self):
        filename, _ = QFileDialog.getSaveFileName(self, "Сохранить холст", "scene.json", "JSON (*.json)")
        if filename:
            self.__paint.saveToFile(filename)

    def onOpen(self):
        filename, _ = QFileDialog.getOpenFileName(self, "Открыть холст", "", "JSON (*.json)")
        if not filename:
            return
        self.__paint.loadFromFile(filename)