# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formIkan.ui'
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
        Form.resize(417, 371)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(80, 30, 271, 101))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.idIkanLabel = QLabel(self.formLayoutWidget)
        self.idIkanLabel.setObjectName(u"idIkanLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.idIkanLabel)

        self.lineID = QLineEdit(self.formLayoutWidget)
        self.lineID.setObjectName(u"lineID")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lineID)

        self.namaIkanLabel = QLabel(self.formLayoutWidget)
        self.namaIkanLabel.setObjectName(u"namaIkanLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.namaIkanLabel)

        self.lineNama = QLineEdit(self.formLayoutWidget)
        self.lineNama.setObjectName(u"lineNama")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.lineNama)

        self.pakanLabel = QLabel(self.formLayoutWidget)
        self.pakanLabel.setObjectName(u"pakanLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.pakanLabel)

        self.cbPakan = QComboBox(self.formLayoutWidget)
        self.cbPakan.addItem("")
        self.cbPakan.addItem("")
        self.cbPakan.addItem("")
        self.cbPakan.setObjectName(u"cbPakan")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.cbPakan)

        self.jenisAirLabel = QLabel(self.formLayoutWidget)
        self.jenisAirLabel.setObjectName(u"jenisAirLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.jenisAirLabel)

        self.cbAir = QComboBox(self.formLayoutWidget)
        self.cbAir.addItem("")
        self.cbAir.addItem("")
        self.cbAir.addItem("")
        self.cbAir.setObjectName(u"cbAir")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.cbAir)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(80, 140, 56, 18))
        self.btnEdit = QPushButton(Form)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(140, 140, 56, 18))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(200, 140, 56, 18))
        self.tableIkan = QTableWidget(Form)
        if (self.tableIkan.columnCount() < 4):
            self.tableIkan.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableIkan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableIkan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableIkan.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableIkan.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tableIkan.setObjectName(u"tableIkan")
        self.tableIkan.setGeometry(QRect(70, 220, 291, 192))
        self.lineFilter = QLineEdit(Form)
        self.lineFilter.setObjectName(u"lineFilter")
        self.lineFilter.setGeometry(QRect(82, 180, 271, 20))
        self.btnCetak = QPushButton(Form)
        self.btnCetak.setObjectName(u"btnCetak")
        self.btnCetak.setGeometry(QRect(260, 140, 56, 18))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.idIkanLabel.setText(QCoreApplication.translate("Form", u"Id Ikan", None))
        self.namaIkanLabel.setText(QCoreApplication.translate("Form", u"Nama Ikan", None))
        self.pakanLabel.setText(QCoreApplication.translate("Form", u"Pakan", None))
        self.cbPakan.setItemText(0, QCoreApplication.translate("Form", u"Pelet", None))
        self.cbPakan.setItemText(1, QCoreApplication.translate("Form", u"Daging Giling", None))
        self.cbPakan.setItemText(2, QCoreApplication.translate("Form", u"Campuran", None))

        self.jenisAirLabel.setText(QCoreApplication.translate("Form", u"Jenis Air", None))
        self.cbAir.setItemText(0, QCoreApplication.translate("Form", u"Tawar", None))
        self.cbAir.setItemText(1, QCoreApplication.translate("Form", u"Sungai", None))
        self.cbAir.setItemText(2, QCoreApplication.translate("Form", u"Laut", None))

        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        ___qtablewidgetitem = self.tableIkan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"Id Ikan", None));
        ___qtablewidgetitem1 = self.tableIkan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama Ikan", None));
        ___qtablewidgetitem2 = self.tableIkan.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Pakan", None));
        ___qtablewidgetitem3 = self.tableIkan.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Jenis Air", None));
        self.btnCetak.setText(QCoreApplication.translate("Form", u"Cetak", None))
    # retranslateUi

