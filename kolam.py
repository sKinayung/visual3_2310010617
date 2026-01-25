import sys
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox, QFileDialog
from PySide6.QtPrintSupport import QPrinter
from PySide6.QtGui import QPageSize, QPageLayout, QTextDocument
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
        self.formKolam.btnCetak.clicked.connect(self.cetakPDF)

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

    def cetakPDF(self):
        path, _ = QFileDialog.getSaveFileName(
            self,
            "Simpan PDF",
            "laporan_data_kolam.pdf",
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

        table = self.formKolam.tableKolam
        rows = table.rowCount()
        cols = table.columnCount()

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
            <h2>LAPORAN DATA KOLAM</h2>
            <table>
                <tr>
        """

        # Header kolom
        for c in range(cols):
            header = table.horizontalHeaderItem(c).text()
            html += f"<th>{header}</th>"
        html += "</tr>"

        # Data tabel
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

        QMessageBox.information(
            self,
            "Sukses",
            "PDF laporan data kolam berhasil dibuat"
        )

