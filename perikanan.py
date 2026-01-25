# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from ikan import ikan
from kolam import kolam
from pemeliharaan import pemeliharaan
from panen import panen
from uji_koding import barang

class perikanan(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        # Variabel untuk load file
        filenya=QFile("form.ui")
        # filenya.open(QFile.ReadOnly)

        #Variabel Loader dari QFile
        muatFile=QUiLoader()
        self.formUtama=muatFile.load(filenya,self)
        self.setCentralWidget(self.formUtama)
        self.resize(self.formUtama.size())
        # Registrasikan menubar di main class
        self.setMenuBar(self.formUtama.menuBar())
        # Buka form Ikan
        self.formUtama.actionJenis_Ikan.triggered.connect(self.bukaIkan)
        # Buka form Kolam
        self.formUtama.actionKolam.triggered.connect(self.bukaKolam)
        # Buka form Pemeliharaan
        self.formUtama.actionPemeliharaan.triggered.connect(self.bukaPemeliharaan)
        # Buka form Panen
        self.formUtama.actionPanen.triggered.connect(self.bukaPanen)


    def bukaIkan(self):
        self.tampil = ikan()
        self.tampil.show()

    def bukaKolam(self):
        self.tampil = kolam()
        self.tampil.show()

    def bukaPemeliharaan(self):
        self.tampil = pemeliharaan()
        self.tampil.show()

    def bukaPanen(self):
        self.tampil=panen()
        self.tampil.show()

    def bukaUji(self):
        self.tampil=barang()
        self.tampil.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = perikanan()
    widget.show()
    sys.exit(app.exec())
