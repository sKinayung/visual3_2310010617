# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_perikanan(object):
    def setupUi(self, perikanan):
        if not perikanan.objectName():
            perikanan.setObjectName(u"perikanan")
        perikanan.resize(800, 600)
        self.actionJenis_Ikan = QAction(perikanan)
        self.actionJenis_Ikan.setObjectName(u"actionJenis_Ikan")
        self.actionPemeliharaan = QAction(perikanan)
        self.actionPemeliharaan.setObjectName(u"actionPemeliharaan")
        self.actionPanen = QAction(perikanan)
        self.actionPanen.setObjectName(u"actionPanen")
        self.actionKolam = QAction(perikanan)
        self.actionKolam.setObjectName(u"actionKolam")
        self.actionUji = QAction(perikanan)
        self.actionUji.setObjectName(u"actionUji")
        self.centralwidget = QWidget(perikanan)
        self.centralwidget.setObjectName(u"centralwidget")
        perikanan.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(perikanan)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 18))
        self.menuHalaman = QMenu(self.menubar)
        self.menuHalaman.setObjectName(u"menuHalaman")
        perikanan.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(perikanan)
        self.statusbar.setObjectName(u"statusbar")
        perikanan.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuHalaman.menuAction())
        self.menuHalaman.addSeparator()
        self.menuHalaman.addAction(self.actionJenis_Ikan)
        self.menuHalaman.addAction(self.actionKolam)
        self.menuHalaman.addAction(self.actionPemeliharaan)
        self.menuHalaman.addAction(self.actionPanen)
        self.menuHalaman.addAction(self.actionUji)

        self.retranslateUi(perikanan)

        QMetaObject.connectSlotsByName(perikanan)
    # setupUi

    def retranslateUi(self, perikanan):
        perikanan.setWindowTitle(QCoreApplication.translate("perikanan", u"perikanan", None))
        self.actionJenis_Ikan.setText(QCoreApplication.translate("perikanan", u"Jenis Ikan", None))
        self.actionPemeliharaan.setText(QCoreApplication.translate("perikanan", u"Pemeliharaan", None))
        self.actionPanen.setText(QCoreApplication.translate("perikanan", u"Panen", None))
        self.actionKolam.setText(QCoreApplication.translate("perikanan", u"Kolam", None))
        self.actionUji.setText(QCoreApplication.translate("perikanan", u"Uji Koding", None))
        self.menuHalaman.setTitle(QCoreApplication.translate("perikanan", u"Halaman", None))
    # retranslateUi

