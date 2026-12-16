from PyQt5 import QtWidgets
import sys
from PyQt5.QtWidgets import QApplication, QWidget,  QMainWindow
from PyQt5.QtGui import QPalette, QColor

class Color(QWidget):
    def __init__(self):
        super().__init__(self)
        self.setAutoFillBackground(True)

        palette = self.palette()
        palette.setColor(QPalette.window, QColor(Color))
        self.setPalette(palette)

class mainwindow(QMainWindow):
    def __init__(self):
        super(mainwindow, self).__init__()
        self.setGeometry(100, 100, 500, 500)

        layout = QtWidgets.QVBoxLayout()

        layout.addWidget(Color("red"))
        layout.addWidget(Color("blue"))
        layout.addWidget(Color("green"))

        widget = QtWidgets()
        widget.setLayout(layout)

        widget = Color("blue")
        self.setCentralWidget(widget)

def app():
    app = QApplication(sys.argv)
    win = mainwindow()
    win.show()
    sys.exit(app.exec_())

app()