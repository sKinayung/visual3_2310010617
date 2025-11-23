import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crud import crud_pemeliharaan


class pemeliharaan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        # Variabel untuk load file
        filenya=QFile("formPemeliharaan.ui")
        # filenya.open(QFile.ReadOnly)

        #Variabel Loader dari QFile
        muatFile=QUiLoader()
        self.formPemeliharaan=muatFile.load(filenya,self)
        # self.setCentralWidget(self.formPemeliharaan)
        self.resize(self.formPemeliharaan.size())

        self.aksiCrud = crud_pemeliharaan()
        self.formPemeliharaan.btnSimpan.clicked.connect(self.aksiSimpanPemeliharaan)
        self.formPemeliharaan.btnEdit.clicked.connect(self.aksiEditPemeliharaan)
        self.formPemeliharaan.btnHapus.clicked.connect(self.aksiHapusPemeliharaan)
        self.tampilDataPemeliharaan()
        self.formPemeliharaan.lineFilter.textChanged.connect(self.filterPemeliharaan)

    def aksiSimpanPemeliharaan(self):
        if not self.formPemeliharaan.lineID.text().strip():
            QMessageBox.information(None, "Informasi", "ID Pemeliharaan Wajib Diisi!")
            self.formPemeliharaan.lineID.setFocus()

        else:
            id=self.formPemeliharaan.lineID.text()
            namaKolam=self.formPemeliharaan.lineKolam.text()
            jenisPemeliharaan=self.formPemeliharaan.cbJenis.currentText()
            self.aksiCrud.simpanPemeliharaan(id, namaKolam, jenisPemeliharaan)
            self.tampilDataPemeliharaan()

    def aksiEditPemeliharaan(self):
        if not self.formPemeliharaan.lineID.text().strip():
            QMessageBox.information(None, "Informasi", "ID Pemeliharaan Wajib Diisi!")
            self.formPemeliharaan.lineID.setFocus()

        else:
            id=self.formPemeliharaan.lineID.text()
            namaKolam=self.formPemeliharaan.lineKolam.text()
            jenisPemeliharaan=self.formPemeliharaan.cbJenis.currentText()
            self.aksiCrud.ubahPemeliharaan(id, namaKolam, jenisPemeliharaan)
            self.tampilDataPemeliharaan()

    def aksiHapusPemeliharaan(self):
        pesan = QMessageBox.information(None, "Informasi", "Apakah Anda Ingin Menghapus Data Ini?",
            QMessageBox.Yes | QMessageBox.No)

        if not self.formPemeliharaan.lineID.text().strip():
            QMessageBox.information(None, "Informasi", "ID Pemeliharaan Wajib Diisi!")
            self.formPemeliharaan.lineID.setFocus()
        else:
            if pesan == QMessageBox.Yes:
                id = int(self.formPemeliharaan.lineID.text())
                self.aksiCrud.hapusPemeliharaan(id)
                self.tampilDataPemeliharaan()
            else:
                pass

    def tampilDataPemeliharaan(self):
        self.formPemeliharaan.tablePemeliharaan.setRowCount(0)
        data=self.aksiCrud.dataPemeliharaan()

        for i, baris in enumerate(data):
            self.formPemeliharaan.tablePemeliharaan.insertRow(i)
            self.formPemeliharaan.tablePemeliharaan.setItem(i,0,QTableWidgetItem(str(baris["id_pemeliharaan"])))
            self.formPemeliharaan.tablePemeliharaan.setItem(i,1,QTableWidgetItem(str(baris["nama_kolam"])))
            self.formPemeliharaan.tablePemeliharaan.setItem(i,2,QTableWidgetItem(str(baris["jenis_kegiatan"])))

    def filterPemeliharaan(self):
        jenis=self.formPemeliharaan.lineFilter.text()
        self.formPemeliharaan.tablePemeliharaan.setRowCount(0)
        data=self.aksiCrud.filterPemeliharaan(jenis)

        for i, baris in enumerate(data):
            self.formPemeliharaan.tablePemeliharaan.insertRow(i)
            self.formPemeliharaan.tablePemeliharaan.setItem(i,0,QTableWidgetItem(str(baris["id_pemeliharaan"])))
            self.formPemeliharaan.tablePemeliharaan.setItem(i,1,QTableWidgetItem(str(baris["nama_kolam"])))
            self.formPemeliharaan.tablePemeliharaan.setItem(i,2,QTableWidgetItem(str(baris["jenis_kegiatan"])))
