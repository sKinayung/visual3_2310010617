import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crud import crud_ikan



class ikan(QWidget):
        def __init__(self,parent=None):
                super().__init__(parent)
                # Variabel untuk load file
                filenya=QFile("formIkan.ui")
                # filenya.open(QFile.ReadOnly)

                #Variabel Loader dari QFile
                muatFile=QUiLoader()
                self.formIkan=muatFile.load(filenya,self)
                # self.setCentralWidget(self.formIkan)
                self.resize(self.formIkan.size())

                self.aksiCrud = crud_ikan()
                self.formIkan.btnSimpan.clicked.connect(self.aksiSimpanIkan)
                self.formIkan.btnEdit.clicked.connect(self.aksiEditIkan)
                self.formIkan.btnHapus.clicked.connect(self.aksiHapusIkan)
                self.tampilDataIkan()
                self.formIkan.lineFilter.textChanged.connect(self.filterIkan)

        def aksiSimpanIkan(self):
                if not self.formIkan.lineID.text().strip():
                        QMessageBox.information(None, "Informasi", "ID Ikan Wajib Diisi!")
                        self.formIkan.lineID.setFocus()

                elif not self.formIkan.lineNama.text().strip():
                        QMessageBox.information(None, "Informasi", "Nama Ikan Wajib Diisi!")
                        self.formIkan.lineNama.setFocus()

                else:
                        id=self.formIkan.lineID.text()
                        namaIkan=self.formIkan.lineNama.text()
                        pakan=self.formIkan.cbPakan.currentText()
                        jenisAir=self.formIkan.cbAir.currentText()
                        self.aksiCrud.simpanIkan(id, namaIkan, pakan, jenisAir)
                        self.tampilDataIkan()

        def aksiEditIkan(self):
                if not self.formIkan.lineID.text().strip():
                        QMessageBox.information(None, "Informasi", "ID Ikan Wajib Diisi!")
                        self.formIkan.lineID.setFocus()

                elif not self.formIkan.lineNama.text().strip():
                        QMessageBox.information(None, "Informasi", "Nama Ikan Wajib Diisi!")
                        self.formIkan.lineNama.setFocus()
                else:
                        id=self.formIkan.lineID.text()
                        namaIkan=self.formIkan.lineNama.text()
                        pakan=self.formIkan.cbPakan.currentText()
                        jenisAir=self.formIkan.cbAir.currentText()
                        self.aksiCrud.ubahIkan(id, namaIkan, pakan, jenisAir)
                        self.tampilDataIkan()

        def aksiHapusIkan(self):
                pesan = QMessageBox.information(None, "Informasi", "Apakah Anda Ingin Menghapus Data Ini?",
                QMessageBox.Yes | QMessageBox.No)
                if not self.formIkan.lineID.text().strip():
                        QMessageBox.information(None, "Informasi", "ID Ikan Wajib Diisi!")
                        self.formIkan.lineID.setFocus()
                else:
                        if pesan==QMessageBox.Yes:
                                id=int(self.formIkan.lineID.text())
                                self.aksiCrud.hapusIkan(id)
                                self.tampilDataIkan()
                        else:
                                pass

        def tampilDataIkan(self):
                self.formIkan.tableIkan.setRowCount(0)
                data=self.aksiCrud.dataIkan()

                for i, baris in enumerate(data):
                        self.formIkan.tableIkan.insertRow(i)
                        self.formIkan.tableIkan.setItem(i,0,QTableWidgetItem(str(baris["id_ikan"])))
                        self.formIkan.tableIkan.setItem(i,1,QTableWidgetItem(str(baris["nama_ikan"])))
                        self.formIkan.tableIkan.setItem(i,2,QTableWidgetItem(str(baris["pakan"])))
                        self.formIkan.tableIkan.setItem(i,3,QTableWidgetItem(str(baris["jenis_air"])))

        def filterIkan(self):
                        nama=self.formIkan.lineFilter.text()
                        self.formIkan.tableIkan.setRowCount(0)
                        data=self.aksiCrud.filterIkan(nama)

                        for i, baris in enumerate(data):
                                self.formIkan.tableIkan.insertRow(i)
                                self.formIkan.tableIkan.setItem(i,0,QTableWidgetItem(str(baris["id_ikan"])))
                                self.formIkan.tableIkan.setItem(i,1,QTableWidgetItem(str(baris["nama_ikan"])))
                                self.formIkan.tableIkan.setItem(i,2,QTableWidgetItem(str(baris["pakan"])))
                                self.formIkan.tableIkan.setItem(i,3,QTableWidgetItem(str(baris["jenis_air"])))
