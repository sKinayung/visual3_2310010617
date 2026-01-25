# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formPanen.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFormLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(449, 389)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(80, 20, 301, 151))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.idPanenLabel = QLabel(self.formLayoutWidget)
        self.idPanenLabel.setObjectName(u"idPanenLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.idPanenLabel)

        self.lineID = QLineEdit(self.formLayoutWidget)
        self.lineID.setObjectName(u"lineID")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lineID)

        self.namaKolamLabel = QLabel(self.formLayoutWidget)
        self.namaKolamLabel.setObjectName(u"namaKolamLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.namaKolamLabel)

        self.lineKolam = QLineEdit(self.formLayoutWidget)
        self.lineKolam.setObjectName(u"lineKolam")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.lineKolam)

        self.namaIkanLabel = QLabel(self.formLayoutWidget)
        self.namaIkanLabel.setObjectName(u"namaIkanLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.namaIkanLabel)

        self.lineIkan = QLineEdit(self.formLayoutWidget)
        self.lineIkan.setObjectName(u"lineIkan")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.lineIkan)

        self.jumlahIkanLabel = QLabel(self.formLayoutWidget)
        self.jumlahIkanLabel.setObjectName(u"jumlahIkanLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.jumlahIkanLabel)

        self.lineJumlah = QLineEdit(self.formLayoutWidget)
        self.lineJumlah.setObjectName(u"lineJumlah")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.lineJumlah)

        self.beratKGLabel = QLabel(self.formLayoutWidget)
        self.beratKGLabel.setObjectName(u"beratKGLabel")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.beratKGLabel)

        self.lineBerat = QLineEdit(self.formLayoutWidget)
        self.lineBerat.setObjectName(u"lineBerat")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.lineBerat)

        self.cariLabel = QLabel(self.formLayoutWidget)
        self.cariLabel.setObjectName(u"cariLabel")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.cariLabel)

        self.lineFilter = QLineEdit(self.formLayoutWidget)
        self.lineFilter.setObjectName(u"lineFilter")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.lineFilter)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(80, 180, 56, 18))
        self.btnEdit = QPushButton(Form)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(140, 180, 56, 18))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(200, 180, 56, 18))
        self.tablePanen = QTableWidget(Form)
        if (self.tablePanen.columnCount() < 5):
            self.tablePanen.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tablePanen.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tablePanen.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tablePanen.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tablePanen.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tablePanen.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tablePanen.setObjectName(u"tablePanen")
        self.tablePanen.setGeometry(QRect(80, 210, 311, 192))
        self.btnCetak = QPushButton(Form)
        self.btnCetak.setObjectName(u"btnCetak")
        self.btnCetak.setGeometry(QRect(260, 180, 56, 18))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.idPanenLabel.setText(QCoreApplication.translate("Form", u"Id Panen", None))
        self.namaKolamLabel.setText(QCoreApplication.translate("Form", u"Nama Kolam", None))
        self.namaIkanLabel.setText(QCoreApplication.translate("Form", u"Nama Ikan", None))
        self.jumlahIkanLabel.setText(QCoreApplication.translate("Form", u"Jumlah Ikan", None))
        self.beratKGLabel.setText(QCoreApplication.translate("Form", u"Berat KG", None))
        self.cariLabel.setText(QCoreApplication.translate("Form", u"Cari", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        ___qtablewidgetitem = self.tablePanen.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"New Column", None));
        ___qtablewidgetitem1 = self.tablePanen.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"ID Panen", None));
        ___qtablewidgetitem2 = self.tablePanen.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Nama Kolam", None));
        ___qtablewidgetitem3 = self.tablePanen.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Ikan", None));
        ___qtablewidgetitem4 = self.tablePanen.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Berat Total", None));
        self.btnCetak.setText(QCoreApplication.translate("Form", u"Cetak", None))
    # retranslateUi

