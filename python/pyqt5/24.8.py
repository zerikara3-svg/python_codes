from PyQt5 import QtWidgets
import sys
from _msgboxForm import Ui_MainWindow
from PyQt5.QtWidgets import QMessageBox

class Window(QtWidgets.QMainWindow):
    def __init__(self):
        super(Window, self).__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.btnexitclicked.connect(self.showdialog)


    def showdialog(self):
        msg = QMessageBox()

        msg.setWindowTitle("close application")
        msg.setText("Are you sure")
        msg.setIcon(QMessageBox.warning)
        msg.setStandardButtons(QMessageBox.Ok  |  QMessageBox.Cancel)
        msg.setDefault(QMessageBox.Cancel)
        msg.setDetailedText("details")
        msg.buttonClicked.connect(self.popup_button)

        
        x = msg.exec_()
        print(x)

    def popup_button(self, i):
        print(i.text())

        if i.text() == "OK":
            print("ok")
            QtWidgets.qApp.quit()
        else:
            print("cancel")

def app():
    app = QtWidgets.QApplication(sys.argv)
    win = Window()
    win.show()
    sys.exit(app.exec_())

app()