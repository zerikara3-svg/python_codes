import sys
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QApplication, QMainWindow, QToolTip
from PyQt5.QtGui import QIcon

class MyWindow(QMainWindow):
    def __int__(self):
        super(MyWindow, self).__init__()

        self.setWindowTitle("first application")    #sekmenin başlığı
        self.setGeometry(200, 200, 700, 700) 
        self.setWindowIcon(QIcon("indir.png"))
        self.setToolTip("my tooltip")
        self.initUI()

    def initUI(self):
        self.lbl_name = QtWidgets.QLabel(self)
        self.lbl_name.setText("name: ")
        self.lbl_name.move(50, 30)

        self.lbl_surname = QtWidgets.QLabel(self)
        self.lbl_surname.setText("surname")
        self.lbl_surname.move(50,70)

        self.txt_name = QtWidgets.QLineEdit(self)   #adı girmek içi kutu koyar
        self.txt_name.move(150, 30)

        self.txt_surname = QtWidgets.QLineEdit(self)
        self.txt_surname.move(150, 70)

        #buton ekleme
        self.btn_save = QtWidgets.QPushButton(self)
        self.btn_save.setText("enter")
        self.btn_save.move(150, 110)
        self.btn_save.clicked.connect(self.clicked)

    def clicked(self):
            print("buton is clicked name: " + self.txt_name.text() + " surname: " + self.txt_surname.txt())


def window():
    app = QApplication(sys.argv)  #uygulama oluşturur  
    win = MyWindow()    #pencere oluşturur

    win.show()
    sys.exit(app.exec_())   #çarpıya basınca uygulamanın kapanmasını sağlar

window()


