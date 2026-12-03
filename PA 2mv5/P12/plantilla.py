from PySide6.QtWidgets import QMainWindow 
from PySide6 import QtWidgets
from ventana_ui import Ui_MainWindow
import sys
import simplecontroller as sc

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        QMainWindow.__init__(self, *args, **kwargs)
        self.setupUi(self)
        
        self.__esp32 = sc.Board("/dev/cu.usbserial-110")
        self.__esp32.pinMode(2, sc.OUTPUT)
        self.__picado = False
        
        self.btn.clicked.connect(self.picado)
        self.dial.valueChanged.connect(self.manda_analogico)
        
        while True:
            print(self.__esp32.digitalRead(15))
        
        
    def manda_analogico(self):
        valor = self.dial.value()
        self.__esp32.analogWrite(2, valor / 255.0)
    
    def picado(self):
        self.__esp32.pinMode(2, sc.OUTPUT)
        self.__picado = not self.__picado
        self.__esp32.digitalWrite(2, self.__picado)
        
        
    
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
