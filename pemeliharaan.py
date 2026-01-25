import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox, QFileDialog
from PySide6.QtPrintSupport import QPrinter
from PySide6.QtGui import QPageSize, QPageLayout, QTextDocument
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
        self.formPemeliharaan.btnCetak.clicked.connect(self.cetakPDF)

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

    def cetakPDF(self):
        path, _ = QFileDialog.getSaveFileName(
            self,
            "Simpan PDF",
            "laporan_data_pemeliharaan.pdf",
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

        table = self.formPemeliharaan.tablePemeliharaan
        rows = table.rowCount()

        # === HEADER MANUAL (ANTI ACAK / NEW COLUMN) ===
        headers = [
            "ID Pemeliharaan",
            "Nama Kolam",
            "Jenis Kegiatan"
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
            <h2>LAPORAN DATA PEMELIHARAAN</h2>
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
            "PDF laporan data pemeliharaan berhasil dibuat"
        )
