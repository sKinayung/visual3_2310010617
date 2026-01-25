import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox, QFileDialog
from PySide6.QtPrintSupport import QPrinter
from PySide6.QtGui import QPainter, QPageSize, QPageLayout, QTextDocument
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
                self.formIkan.btnCetak.clicked.connect(self.cetakPDF)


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

        def cetakPDF(self):
            path, _ = QFileDialog.getSaveFileName(
                self, "Simpan PDF", "laporan_data_ikan.pdf", "PDF Files (*.pdf)"
            )
            if not path:
                return

            # === PRINTER ===
            printer = QPrinter(QPrinter.HighResolution)
            printer.setOutputFormat(QPrinter.PdfFormat)
            printer.setOutputFileName(path)
            printer.setPageSize(QPageSize(QPageSize.A4))
            printer.setPageOrientation(QPageLayout.Portrait)

            # === BUILD HTML ===
            table = self.formIkan.tableIkan
            rows = table.rowCount()
            cols = table.columnCount()

            html = """
            <html>
            <head>
            <style>
                body { font-family: "Times New Roman"; font-size: 11pt; }
                h2 { text-align: center; }
                table { border-collapse: collapse; width: 100%; }
                th, td {
                    border: 1px solid black;
                    padding: 6px;
                    text-align: left;
                }
                th {
                    background-color: #f0f0f0;
                    text-align: center;
                }
            </style>
            </head>
            <body>
                <h2>LAPORAN DATA IKAN</h2>
                <table>
                    <tr>
            """

            # Header
            for c in range(cols):
                html += f"<th>{table.horizontalHeaderItem(c).text()}</th>"
            html += "</tr>"

            # Data
            for r in range(rows):
                html += "<tr>"
                for c in range(cols):
                    item = table.item(r, c)
                    html += f"<td>{item.text() if item else ''}</td>"
                html += "</tr>"

            html += """
                </table>
            </body>
            </html>
            """

            # === CETAK ===
            doc = QTextDocument()
            doc.setHtml(html)
            doc.print_(printer)


            QMessageBox.information(self, "Sukses", "PDF berhasil dibuat dengan rapi")



