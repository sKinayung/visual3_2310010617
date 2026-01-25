# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formPemeliharaan.ui'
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
        Form.resize(424, 405)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(60, 20, 301, 71))
        self.formLayout_2 = QFormLayout(self.formLayoutWidget)
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.formLayout_2.setContentsMargins(0, 0, 0, 0)
        self.idPemeliharaanLabel = QLabel(self.formLayoutWidget)
        self.idPemeliharaanLabel.setObjectName(u"idPemeliharaanLabel")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.idPemeliharaanLabel)

        self.lineID = QLineEdit(self.formLayoutWidget)
        self.lineID.setObjectName(u"lineID")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lineID)

        self.jenisPemeliharaanLabel = QLabel(self.formLayoutWidget)
        self.jenisPemeliharaanLabel.setObjectName(u"jenisPemeliharaanLabel")

        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.LabelRole, self.jenisPemeliharaanLabel)

        self.cbJenis = QComboBox(self.formLayoutWidget)
        self.cbJenis.addItem("")
        self.cbJenis.addItem("")
        self.cbJenis.addItem("")
        self.cbJenis.setObjectName(u"cbJenis")

        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.FieldRole, self.cbJenis)

        self.kolamLabel = QLabel(self.formLayoutWidget)
        self.kolamLabel.setObjectName(u"kolamLabel")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.LabelRole, self.kolamLabel)

        self.lineKolam = QLineEdit(self.formLayoutWidget)
        self.lineKolam.setObjectName(u"lineKolam")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.FieldRole, self.lineKolam)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 110, 56, 18))
        self.btnEdit = QPushButton(Form)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(130, 110, 56, 18))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(200, 110, 56, 18))
        self.lineFilter = QLineEdit(Form)
        self.lineFilter.setObjectName(u"lineFilter")
        self.lineFilter.setGeometry(QRect(60, 140, 301, 20))
        self.tablePemeliharaan = QTableWidget(Form)
        if (self.tablePemeliharaan.columnCount() < 3):
            self.tablePemeliharaan.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.tablePemeliharaan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tablePemeliharaan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tablePemeliharaan.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.tablePemeliharaan.setObjectName(u"tablePemeliharaan")
        self.tablePemeliharaan.setGeometry(QRect(60, 170, 301, 192))
        self.btnCetak = QPushButton(Form)
        self.btnCetak.setObjectName(u"btnCetak")
        self.btnCetak.setGeometry(QRect(270, 110, 56, 18))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.idPemeliharaanLabel.setText(QCoreApplication.translate("Form", u"Id Pemeliharaan", None))
        self.jenisPemeliharaanLabel.setText(QCoreApplication.translate("Form", u"Jenis Pemeliharaan", None))
        self.cbJenis.setItemText(0, QCoreApplication.translate("Form", u"Pemberian Pakan", None))
        self.cbJenis.setItemText(1, QCoreApplication.translate("Form", u"Pembersihan", None))
        self.cbJenis.setItemText(2, QCoreApplication.translate("Form", u"Cek Kualitas Air", None))

        self.kolamLabel.setText(QCoreApplication.translate("Form", u"Kolam", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        ___qtablewidgetitem = self.tablePemeliharaan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"Id Pemeliharaan", None));
        ___qtablewidgetitem1 = self.tablePemeliharaan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Kolam", None));
        ___qtablewidgetitem2 = self.tablePemeliharaan.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Jenis Pemeliharaan", None));
        self.btnCetak.setText(QCoreApplication.translate("Form", u"Cetak", None))
    # retranslateUi

