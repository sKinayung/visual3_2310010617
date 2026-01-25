import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crud import ujiKoding

class barang(QWidget):
        def __init__(self,parent=None):
                super().__init__(parent)
                # Variabel untuk load file
                filenya=QFile("uji_koding.ui")
                # filenya.open(QFile.ReadOnly)

                #Variabel Loader dari QFile
                muatFile=QUiLoader()
                self.uji_koding=muatFile.load(filenya,self)
                # self.setCentralWidget(self.uji_koding)
                self.resize(self.uji_koding.size())

                self.aksiCrud = ujiKoding()
                self.uji_koding.btnSimpan.clicked.connect(self.aksiSimpanBarang)
                self.uji_koding.btnHapus.clicked.connect(self.aksiHapusBarang)

        def aksiSimpanBarang(self):
                if not self.uji_koding.kodeBarangEdit.text().strip():
                        QMessageBox.information(None, "Informasi", "ID Barang Wajib Diisi!")
                        self.uji_koding.kodeBarangEdit.setFocus()

                elif not self.uji_koding.namaBarangEdit.text().strip():
                        QMessageBox.information(None, "Informasi", "Nama Barang Wajib Diisi!")
                        self.uji_koding.namaBarangEdit.setFocus()

                elif not self.uji_koding.hargaEdit.text().strip():
                        QMessageBox.information(None, "Informasi", "Harga Barang Wajib Diisi!")
                        self.uji_koding.hargaEdit.setFocus()

                # if self.uji_koding.hargaEdit.currentText() < 100000:
                #     statusBarang() = "Mahal"
                #     else:
                #         statusBarang() = "Murah"

                else:
                        id=self.uji_koding.kodeBarangEdit.text()
                        namaBarang=self.uji_koding.namaBarangEdit.text()
                        hargaBarang=self.uji_koding.hargaEdit.text()
                        self.aksiCrud.simpanBarang(id, namaBarang, hargaBarang)

        def aksiHapusBarang(self):
                pesan = QMessageBox.information(None, "Informasi", "Apakah Anda Ingin Menghapus Data Ini?",
                QMessageBox.Yes | QMessageBox.No)
                if not self.uji_koding.kodeBarangEdit.text().strip():
                        QMessageBox.information(None, "Informasi", "Kode Barang Wajib Diisi!")
                        self.uji_koding.kodeBarangEdit.setFocus()
                else:
                        if pesan==QMessageBox.Yes:
                                id=int(self.formBarang.kodeBarangEdit.text())
                                self.aksiCrud.hapusBarang(id)
                        else:
                                pass


# Status barang belum ditentukan
