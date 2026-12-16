from PyQt5 import QtWidgets
import sys
from _radiobuttonFrom import Ui_MainWindow


class Window(QtWidgets.QMainWindow):
    def __init__(self):
        super(Window, self).__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.radioButton_1.setChecked(True)
        self.ui.radioButton_4.setChecked(True)

        self.ui.radipButton_1.toggled.connect(self.onClicked)
        self.ui.radipButton_2.toggled.connect(self.onClicked)
        self.ui.radipButton_3.toggled.connect(self.onClicked)

    def onClicked(self):
        rb = self.sender()

        if rb.isChecked():
            print(rb.text())




app = QtWidgets.QApplication(sys.argv)
win = Window()
win.show()
sys.exit(app.exec_())

