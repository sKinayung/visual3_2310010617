import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crud import crud_panen

class panen(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        # Variabel untuk load file
        filenya=QFile("formPanen.ui")
        # filenya.open(QFile.ReadOnly)

        #Variabel Loader dari QFile
        muatFile=QUiLoader()
        self.formPanen=muatFile.load(filenya,self)
        # self.setCentralWidget(self.formPanen)
        self.resize(self.formPanen.size())

        self.aksiCrud = crud_panen()
        self.formPanen.btnSimpan.clicked.connect(self.aksiSimpanPanen)
        self.formPanen.btnEdit.clicked.connect(self.aksiEditPanen)
        self.formPanen.btnHapus.clicked.connect(self.aksiHapusPanen)
        self.tampilDataPanen()
        self.formPanen.lineFilter.textChanged.connect(self.filterPanen)

    def aksiSimpanPanen(self):
        if not self.formPanen.lineID.text().strip():
            QMessageBox.information(None, "Informasi", "ID Panen Wajib Diisi!")
            self.formPanen.lineID.setFocus()
        if not self.formPanen.lineKolam.text().strip():
            QMessageBox.information(None, "Informasi", "Nama Kolam Wajib Diisi!")
            self.formPanen.lineKolam.setFocus()
        if not self.formPanen.lineJumlah.text().strip():
            QMessageBox.information(None, "Informasi", "Jumlah Ikan Wajib Diisi!")
            self.formPanen.lineJumlah.setFocus()
        if not self.formPanen.lineIkan.text().strip():
            QMessageBox.information(None, "Informasi", "Ikan Wajib Diisi!")
            self.formPanen.lineIkan.setFocus()
        if not self.formPanen.lineBerat.text().strip():
            QMessageBox.information(None, "Informasi", "Berat Total Wajib Diisi!")
            self.formPanen.lineBerat.setFocus()

        else:
            id=self.formPanen.lineID.text()
            namaKolam=self.formPanen.lineKolam.text()
            namaIkan=self.formPanen.lineIkan.text()
            jumlahIkan=self.formPanen.lineJumlah.text()
            beratIkan=self.formPanen.lineBerat.text()
            self.aksiCrud.simpanPanen(id, namaKolam, namaIkan, jumlahIkan, beratIkan)
            self.tampilDataPanen()

    def aksiEditPanen(self):
        if not self.formPanen.lineID.text().strip():
            QMessageBox.information(None, "Informasi", "ID Panen Wajib Diisi!")
            self.formPanen.lineID.setFocus()
        if not self.formPanen.lineKolam.text().strip():
            QMessageBox.information(None, "Informasi", "Nama Kolam Wajib Diisi!")
            self.formPanen.lineKolam.setFocus()
        if not self.formPanen.lineJumlah.text().strip():
            QMessageBox.information(None, "Informasi", "Jumlah Ikan Wajib Diisi!")
            self.formPanen.lineJumlah.setFocus()
        if not self.formPanen.lineIkan.text().strip():
            QMessageBox.information(None, "Informasi", "Ikan Wajib Diisi!")
            self.formPanen.lineIkan.setFocus()
        if not self.formPanen.lineBerat.text().strip():
            QMessageBox.information(None, "Informasi", "Berat Total Wajib Diisi!")
            self.formPanen.lineBerat.setFocus()

        else:
            id=self.formPanen.lineID.text()
            namaKolam=self.formPanen.lineKolam.text()
            namaIkan=self.formPanen.lineIkan.text()
            jumlahIkan=self.formPanen.lineJumlah.text()
            beratIkan=self.formPanen.lineBerat.text()
            self.aksiCrud.ubahPanen(id, namaKolam, namaIkan, jumlahIkan, beratIkan)
            self.tampilDataPanen()

    def aksiHapusPanen(self):
        pesan = QMessageBox.information(None, "Informasi", "Apakah Anda Ingin Menghapus Data Ini?",
            QMessageBox.Yes | QMessageBox.No)

        if not self.formPanen.lineID.text().strip():
            QMessageBox.information(None, "Informasi", "ID Panen Wajib Diisi!")
            self.formPanen.lineID.setFocus()
        else:
            if pesan == QMessageBox.Yes:
                id = int(self.formPanen.lineID.text())
                self.aksiCrud.hapusPanen(id)
                self.tampilDataPanen()
            else:
                pass

    def tampilDataPanen(self):
        self.formPanen.tablePanen.setRowCount(0)
        data=self.aksiCrud.dataPanen()

        for i, baris in enumerate(data):
            self.formPanen.tablePanen.insertRow(i)
            self.formPanen.tablePanen.setItem(i,0,QTableWidgetItem(str(baris["id_panen"])))
            self.formPanen.tablePanen.setItem(i,1,QTableWidgetItem(str(baris["nama_kolam"])))
            self.formPanen.tablePanen.setItem(i,2,QTableWidgetItem(str(baris["nama_ikan"])))
            self.formPanen.tablePanen.setItem(i,3,QTableWidgetItem(str(baris["jumlah_ikan"])))
            self.formPanen.tablePanen.setItem(i,4,QTableWidgetItem(str(baris["berat_total_kg"])))

    def filterPanen(self):
        nama=self.formPanen.lineFilter.text()
        self.formPanen.tablePanen.setRowCount(0)
        data=self.aksiCrud.filterPanen(nama)

        for i, baris in enumerate(data):
            self.formPanen.tablePanen.insertRow(i)
            self.formPanen.tablePanen.setItem(i,0,QTableWidgetItem(str(baris["id_panen"])))
            self.formPanen.tablePanen.setItem(i,1,QTableWidgetItem(str(baris["nama_kolam"])))
            self.formPanen.tablePanen.setItem(i,2,QTableWidgetItem(str(baris["nama_ikan"])))
            self.formPanen.tablePanen.setItem(i,3,QTableWidgetItem(str(baris["jumlah_ikan"])))
            self.formPanen.tablePanen.setItem(i,4,QTableWidgetItem(str(baris["berat_total_kg"])))
