# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formKolam.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(542, 390)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(50, 20, 381, 181))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.idKolamLabel = QLabel(self.formLayoutWidget)
        self.idKolamLabel.setObjectName(u"idKolamLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.idKolamLabel)

        self.namaKolamLabel = QLabel(self.formLayoutWidget)
        self.namaKolamLabel.setObjectName(u"namaKolamLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.namaKolamLabel)

        self.lineKolam = QLineEdit(self.formLayoutWidget)
        self.lineKolam.setObjectName(u"lineKolam")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.lineKolam)

        self.kapasitasIkanLabel = QLabel(self.formLayoutWidget)
        self.kapasitasIkanLabel.setObjectName(u"kapasitasIkanLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.kapasitasIkanLabel)

        self.lineKapasitas = QLineEdit(self.formLayoutWidget)
        self.lineKapasitas.setObjectName(u"lineKapasitas")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.lineKapasitas)

        self.luasKolamLabel = QLabel(self.formLayoutWidget)
        self.luasKolamLabel.setObjectName(u"luasKolamLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.luasKolamLabel)

        self.lineLuas = QLineEdit(self.formLayoutWidget)
        self.lineLuas.setObjectName(u"lineLuas")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.lineLuas)

        self.jenisAirLabel = QLabel(self.formLayoutWidget)
        self.jenisAirLabel.setObjectName(u"jenisAirLabel")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.jenisAirLabel)

        self.cbAir = QComboBox(self.formLayoutWidget)
        self.cbAir.addItem("")
        self.cbAir.addItem("")
        self.cbAir.addItem("")
        self.cbAir.setObjectName(u"cbAir")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.cbAir)

        self.btnSimpan = QPushButton(self.formLayoutWidget)
        self.btnSimpan.setObjectName(u"btnSimpan")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.SpanningRole, self.btnSimpan)

        self.btnEdit = QPushButton(self.formLayoutWidget)
        self.btnEdit.setObjectName(u"btnEdit")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.SpanningRole, self.btnEdit)

        self.lineID = QLineEdit(self.formLayoutWidget)
        self.lineID.setObjectName(u"lineID")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lineID)

        self.btnHapus = QPushButton(self.formLayoutWidget)
        self.btnHapus.setObjectName(u"btnHapus")

        self.formLayout.setWidget(7, QFormLayout.ItemRole.SpanningRole, self.btnHapus)

        self.lineFilter = QLineEdit(Form)
        self.lineFilter.setObjectName(u"lineFilter")
        self.lineFilter.setGeometry(QRect(50, 240, 381, 20))
        self.tableKolam = QTableWidget(Form)
        if (self.tableKolam.columnCount() < 5):
            self.tableKolam.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableKolam.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableKolam.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableKolam.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableKolam.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableKolam.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tableKolam.setObjectName(u"tableKolam")
        self.tableKolam.setGeometry(QRect(50, 270, 381, 191))
        self.btnCetak = QPushButton(Form)
        self.btnCetak.setObjectName(u"btnCetak")
        self.btnCetak.setGeometry(QRect(50, 210, 56, 18))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.idKolamLabel.setText(QCoreApplication.translate("Form", u"Id Kolam", None))
        self.namaKolamLabel.setText(QCoreApplication.translate("Form", u"Nama Kolam", None))
        self.kapasitasIkanLabel.setText(QCoreApplication.translate("Form", u"Kapasitas Ikan", None))
        self.luasKolamLabel.setText(QCoreApplication.translate("Form", u"Luas Kolam", None))
        self.jenisAirLabel.setText(QCoreApplication.translate("Form", u"Jenis Air", None))
        self.cbAir.setItemText(0, QCoreApplication.translate("Form", u"Tawar", None))
        self.cbAir.setItemText(1, QCoreApplication.translate("Form", u"Laut", None))
        self.cbAir.setItemText(2, QCoreApplication.translate("Form", u"Payau", None))

        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        ___qtablewidgetitem = self.tableKolam.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"Id Kolam", None));
        ___qtablewidgetitem1 = self.tableKolam.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama Kolam", None));
        ___qtablewidgetitem2 = self.tableKolam.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Kapasitas Ikan", None));
        ___qtablewidgetitem3 = self.tableKolam.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Luas", None));
        ___qtablewidgetitem4 = self.tableKolam.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Jenis Air", None));
        self.btnCetak.setText(QCoreApplication.translate("Form", u"Cetak", None))
    # retranslateUi

