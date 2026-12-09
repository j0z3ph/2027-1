# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'untitled.ui'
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
        MainWindow.resize(304, 341)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.btn = QPushButton(self.centralwidget)
        self.btn.setObjectName(u"btn")
        self.btn.setGeometry(QRect(20, 20, 261, 101))
        font = QFont()
        font.setPointSize(20)
        self.btn.setFont(font)
        self.dial = QDial(self.centralwidget)
        self.dial.setObjectName(u"dial")
        self.dial.setGeometry(QRect(60, 140, 171, 111))
        self.dial.setMaximum(255)
        self.led = QRadioButton(self.centralwidget)
        self.led.setObjectName(u"led")
        self.led.setEnabled(False)
        self.led.setGeometry(QRect(120, 260, 99, 20))
        self.analog = QSlider(self.centralwidget)
        self.analog.setObjectName(u"analog")
        self.analog.setGeometry(QRect(230, 130, 22, 160))
        self.analog.setMaximum(100)
        self.analog.setOrientation(Qt.Orientation.Vertical)
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Ventana", None))
        self.btn.setText(QCoreApplication.translate("MainWindow", u"No Apretar", None))
        self.led.setText(QCoreApplication.translate("MainWindow", u"LED", None))
    # retranslateUi

