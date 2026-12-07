from PySide6.QtWidgets import QMainWindow 
from PySide6 import QtWidgets
from PySide6.QtGui import QKeyEvent
from untitled_ui import Ui_MainWindow
import sys

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        QMainWindow.__init__(self, *args, **kwargs)
        self.setupUi(self)
        
    def imprime(self, valor):
        ant = self.label.text()
        self.label.setText(ant + str(valor))
        
    def keyPressEvent(self, event: QKeyEvent):
        if event.key() >= 48 and event.key() <= 57:
            self.imprime(event.key() - 48)
        return super().keyPressEvent(event)
    
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
