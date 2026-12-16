import sys
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QApplication, QMainWindow

class MainForm(QMainWindow):
    def __init__(self):
        super(MainForm, self).__init__()
        self.setWindowTitle("calculator")
        self.setGeometry(200, 200, 500, 500)
        self.initUI()

    def initUI(self):
        self.lbl_sayi1 = QtWidgets.QLabel(self)
        self.lbl_sayi1.setText("number 1: ")
        self.lbl_sayi1.move(50, 30)

        self.txt_sayi1 = QtWidgets.QLineEdit(self)
        self.txt_sayi1.move(150, 30)
        self.txt_sayi1.resize(200, 32)

        self.lbl_sayi1 = QtWidgets.QLabel(self)
        self.lbl_sayi1.setText("number 1: ")
        self.lbl_sayi1.move(50, 80)

        self.txt_sayi2 = QtWidgets.QLineEdit(self)
        self.txt_sayi2.move(150, 80)
        self.txt_sayi2.resize(200, 32)

        self.btn_topla = QtWidgets.QPushButton(self)
        self.btn_topla.setText("toplama")
        self.btn_topla.move(150, 130)
        self.btn_topla.clicked.connect(self.hesap)

        self.btn_cikar = QtWidgets.QPushButton(self)
        self.btn_cikar.setText("cikartma")
        self.btn_cikar.move(150, 170)
        self.btn_cikar.clicked.connect(self.hesap)

        self.btn_carpma = QtWidgets.QPushButton(self)
        self.btn_carpma.setText("carpma")
        self.btn_carpma.move(150, 210)
        self.btn_carpma.clicked.connect(self.hesap)

        self.btn_bolme = QtWidgets.QPushButton(self)
        self.btn_bolme.setText("bolme")
        self.btn_bolme.move(150, 250)
        self.btn_bolme.clicked.connect(self.hesap)

        self.lbl_sonuc = QtWidgets.QLabel(self)
        self.lbl_sonuc.setText("sonuç ")
        self.lbl_sonuc.move(150, 290)
    '''
    def toplama(self):
        result = int(self.txt_sayi1.text()) + int(self.txt_sayi2.text())
        self.lbl_sonuc.setText("sonuç: " + str(result))

    def cikarma(self):
            result = int(self.txt_sayi1.text()) - int(self.txt_sayi2.text())
            self.lbl_sonuc.setText("sonuç: " + str(result))

    def carpmaa(self):
            result = int(self.txt_sayi1.text()) * int(self.txt_sayi2.text())
            self.lbl_sonuc.setText("sonuç: " + str(result))

    def bolmee(self):
            result = int(self.txt_sayi1.text()) / int(self.txt_sayi2.text())
            self.lbl_sonuc.setText("sonuç: " + str(result))
    '''

    def hesap(self):
        sender = self.sender().text()

        if sender == "toplama":
            result = int(self.txt_sayi1.text()) + int(self.txt_sayi2.text())
        elif sender == "cikartma":
            result = int(self.txt_sayi1.text()) - int(self.txt_sayi2.text())
        elif sender == "carpma":
            result = int(self.txt_sayi1.text()) * int(self.txt_sayi2.text())
        elif sender == "bolme":
            result = int(self.txt_sayi1.text()) / int(self.txt_sayi2.text())
        self.lbl_sonuc.setText("sonuç: " + str(result))

    
def app():
    app = QApplication(sys.argv)
    win = MainForm()
    win.show()
    sys.exit(app.exec_())

app()


        