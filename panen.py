import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox, QFileDialog
from PySide6.QtPrintSupport import QPrinter
from PySide6.QtGui import QPageSize, QPageLayout, QTextDocument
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
        self.formPanen.btnCetak.clicked.connect(self.cetakPDF)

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

    def cetakPDF(self):
        path, _ = QFileDialog.getSaveFileName(
            self,
            "Simpan PDF",
            "laporan_data_panen.pdf",
            "PDF Files (*.pdf)"
        )
        if not path:
            return

        # === PRINTER ===
        printer = QPrinter(QPrinter.HighResolution)
        printer.setOutputFormat(QPrinter.PdfFormat)
        printer.setOutputFileName(path)
        printer.setPageSize(QPageSize(QPageSize.A4))
        printer.setPageOrientation(QPageLayout.Portrait)

        table = self.formPanen.tablePanen
        rows = table.rowCount()

        # === HEADER MANUAL (ANTI "New Column") ===
        headers = [
            "ID Panen",
            "Tanggal Panen",
            "Kolam",
            "Jumlah Ikan",
            "Berat Total (Kg)"
        ]

        # === HTML ===
        html = """
        <html>
        <head>
        <style>
            body {
                font-family: "Times New Roman";
                font-size: 11pt;
            }
            h2 {
                text-align: center;
            }
            table {
                border-collapse: collapse;
                width: 100%;
            }
            th, td {
                border: 1px solid black;
                padding: 6px;
            }
            th {
                background-color: #f0f0f0;
                text-align: center;
            }
        </style>
        </head>
        <body>
            <h2>LAPORAN DATA PANEN</h2>
            <table>
                <tr>
        """

        # Header
        for h in headers:
            html += f"<th>{h}</th>"
        html += "</tr>"

        # Data
        for r in range(rows):
            html += "<tr>"
            for c in range(len(headers)):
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

        QMessageBox.information(
            self,
            "Sukses",
            "PDF laporan data panen berhasil dibuat"
        )
