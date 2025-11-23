import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crud import crud_kolam


class kolam(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        # Variabel untuk load file
        filenya=QFile("formKolam.ui")
        # filenya.open(QFile.ReadOnly)

        #Variabel Loader dari QFile
        muatFile=QUiLoader()
        self.formKolam=muatFile.load(filenya,self)
        # self.setCentralWidget(self.formKolam)
        self.resize(self.formKolam.size())

        self.aksiCrud = crud_kolam()
        self.formKolam.btnSimpan.clicked.connect(self.aksiSimpanKolam)
        self.formKolam.btnEdit.clicked.connect(self.aksiEditKolam)
        self.formKolam.btnHapus.clicked.connect(self.aksiHapusKolam)
        self.tampilDataKolam()
        self.formKolam.lineFilter.textChanged.connect(self.filterKolam)

    def aksiSimpanKolam(self):
        if not self.formKolam.lineID.text().strip():
            QMessageBox.information(None, "Informasi", "ID Kolam Wajib Diisi!")
            self.formKolam.lineID.setFocus()

        elif not self.formKolam.lineKolam.text().strip():
            QMessageBox.information(None, "Informasi", "Nama Kolam Wajib Diisi!")
            self.formKolam.lineKolam.setFocus()

        elif not self.formKolam.lineKapasitas.text().strip():
            QMessageBox.information(None, "Informasi", "Kapasitas Kolam Wajib Diisi!")
            self.formKolam.lineKapasitas.setFocus()

        elif not self.formKolam.lineLuas.text().strip():
            QMessageBox.information(None, "Informasi", "Luas Kolam Wajib Diisi!")
            self.formKolam.lineLuas.setFocus()

        else:
            id=self.formKolam.lineID.text()
            namaKolam=self.formKolam.lineKolam.text()
            kapasitasKolam=self.formKolam.lineKapasitas.text()
            luasKolam=self.formKolam.lineLuas.text()
            jenisAir=self.formKolam.cbAir.currentText()
            self.aksiCrud.simpanKolam(id, namaKolam, kapasitasKolam, luasKolam, jenisAir)
            self.tampilDataKolam()

    def aksiEditKolam(self):
        if not self.formKolam.lineID.text().strip():
            QMessageBox.information(None, "Informasi", "ID Kolam Wajib Diisi!")
            self.formKolam.lineID.setFocus()

        elif not self.formKolam.lineKolam.text().strip():
            QMessageBox.information(None, "Informasi", "Nama Kolam Wajib Diisi!")
            self.formKolam.lineKolam.setFocus()

        elif not self.formKolam.lineKapasitas.text().strip():
            QMessageBox.information(None, "Informasi", "Kapasitas Kolam Wajib Diisi!")
            self.formKolam.lineKapasitas.setFocus()

        elif not self.formKolam.lineLuas.text().strip():
            QMessageBox.information(None, "Informasi", "Luas Kolam Wajib Diisi!")
            self.formKolam.lineLuas.setFocus()

        else:
            id=self.formKolam.lineID.text()
            namaKolam=self.formKolam.lineKolam.text()
            kapasitasKolam=self.formKolam.lineKapasitas.text()
            luasKolam=self.formKolam.lineLuas.text()
            jenisAir=self.formKolam.cbAir.currentText()
            self.aksiCrud.ubahKolam(id, namaKolam, kapasitasKolam, luasKolam, jenisAir)
            self.tampilDataKolam()

    def aksiHapusKolam(self):
        pesan = QMessageBox.information(None, "Informasi", "Apakah Anda Ingin Menghapus Data Ini?",
            QMessageBox.Yes | QMessageBox.No)

        if not self.formKolam.lineID.text().strip():
            QMessageBox.information(None, "Informasi", "ID Kolam Wajib Diisi!")
            self.formKolam.lineID.setFocus()
        else:
            if pesan == QMessageBox.Yes:
                id = int(self.formKolam.lineID.text())
                self.aksiCrud.hapusKolam(id)
                self.tampilDataKolam()
            else:
                pass

    def tampilDataKolam(self):
        self.formKolam.tableKolam.setRowCount(0)
        data=self.aksiCrud.dataKolam()

        for i, baris in enumerate(data):
            self.formKolam.tableKolam.insertRow(i)
            self.formKolam.tableKolam.setItem(i,0,QTableWidgetItem(str(baris["id_kolam"])))
            self.formKolam.tableKolam.setItem(i,1,QTableWidgetItem(str(baris["nama_kolam"])))
            self.formKolam.tableKolam.setItem(i,2,QTableWidgetItem(str(baris["kapasitas_ikan"])))
            self.formKolam.tableKolam.setItem(i,3,QTableWidgetItem(str(baris["luas_m2"])))
            self.formKolam.tableKolam.setItem(i,4,QTableWidgetItem(str(baris["jenis_air"])))

    def filterKolam(self):
        nama=self.formKolam.lineFilter.text()
        self.formKolam.tableKolam.setRowCount(0)
        data=self.aksiCrud.filterKolam(nama)

        for i, baris in enumerate(data):
            self.formKolam.tableKolam.insertRow(i)
            self.formKolam.tableKolam.setItem(i,0,QTableWidgetItem(str(baris["id_kolam"])))
            self.formKolam.tableKolam.setItem(i,1,QTableWidgetItem(str(baris["nama_kolam"])))
            self.formKolam.tableKolam.setItem(i,2,QTableWidgetItem(str(baris["kapasitas_ikan"])))
            self.formKolam.tableKolam.setItem(i,3,QTableWidgetItem(str(baris["luas_m2"])))
            self.formKolam.tableKolam.setItem(i,4,QTableWidgetItem(str(baris["jenis_air"])))
