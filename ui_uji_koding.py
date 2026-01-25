# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'uji_koding.ui'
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
from PySide6.QtWidgets import (QApplication, QFormLayout, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(400, 300)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(30, 20, 301, 91))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.kodeBarangLabel = QLabel(self.formLayoutWidget)
        self.kodeBarangLabel.setObjectName(u"kodeBarangLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.kodeBarangLabel)

        self.kodeBarangEdit = QLineEdit(self.formLayoutWidget)
        self.kodeBarangEdit.setObjectName(u"kodeBarangEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.kodeBarangEdit)

        self.namaBarangLabel = QLabel(self.formLayoutWidget)
        self.namaBarangLabel.setObjectName(u"namaBarangLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.namaBarangLabel)

        self.namaBarangEdit = QLineEdit(self.formLayoutWidget)
        self.namaBarangEdit.setObjectName(u"namaBarangEdit")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.namaBarangEdit)

        self.hargaLabel = QLabel(self.formLayoutWidget)
        self.hargaLabel.setObjectName(u"hargaLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.hargaLabel)

        self.hargaEdit = QLineEdit(self.formLayoutWidget)
        self.hargaEdit.setObjectName(u"hargaEdit")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.hargaEdit)

        self.btnSimpan = QPushButton(self.formLayoutWidget)
        self.btnSimpan.setObjectName(u"btnSimpan")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.btnSimpan)

        self.btnHapus = QPushButton(self.formLayoutWidget)
        self.btnHapus.setObjectName(u"btnHapus")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.btnHapus)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.kodeBarangLabel.setText(QCoreApplication.translate("Form", u"Kode Barang", None))
        self.namaBarangLabel.setText(QCoreApplication.translate("Form", u"Nama Barang", None))
        self.hargaLabel.setText(QCoreApplication.translate("Form", u"Harga", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
    # retranslateUi

