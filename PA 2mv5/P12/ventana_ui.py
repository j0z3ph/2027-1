# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ventana.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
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
from PySide6.QtWidgets import (QApplication, QDial, QMainWindow, QPushButton,
    QRadioButton, QSizePolicy, QSlider, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(308, 323)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.btn = QPushButton(self.centralwidget)
        self.btn.setObjectName(u"btn")
        self.btn.setGeometry(QRect(50, 30, 211, 111))
        font = QFont()
        font.setFamilies([u"Mi Letra Fea"])
        font.setPointSize(40)
        self.btn.setFont(font)
        self.dial = QDial(self.centralwidget)
        self.dial.setObjectName(u"dial")
        self.dial.setGeometry(QRect(80, 160, 151, 101))
        self.dial.setMaximum(255)
        self.led = QRadioButton(self.centralwidget)
        self.led.setObjectName(u"led")
        self.led.setEnabled(True)
        self.led.setGeometry(QRect(140, 280, 111, 16))
        self.led.setCheckable(True)
        self.analog = QSlider(self.centralwidget)
        self.analog.setObjectName(u"analog")
        self.analog.setGeometry(QRect(240, 160, 22, 131))
        self.analog.setMaximum(100)
        self.analog.setOrientation(Qt.Orientation.Vertical)
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Puertos", None))
        self.btn.setText(QCoreApplication.translate("MainWindow", u"Picame", None))
        self.led.setText(QCoreApplication.translate("MainWindow", u"LED", None))
    # retranslateUi

