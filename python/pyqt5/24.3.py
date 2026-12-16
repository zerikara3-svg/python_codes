from PyQt5 import QtWidgets
import sys
from mainwindow import Ui_mainwindow

class App(QtWidgets.QMainWindow):
    def __init__(self, ):
        super(App, self).__init__()
        self.ui = Ui_mainwindow()
        self.ui.setupUi(self)

def app():
    app = QtWidgets.QApplication(sys.argv)
    win = App()
    win.show()
    sys.exit(app.exec_())

app()