from PySide6.QtWidgets import QMainWindow 
from PySide6 import QtWidgets
from untitled_ui import Ui_MainWindow
import sys
import simplecontroller as sc

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        QMainWindow.__init__(self, *args, **kwargs)
        self.setupUi(self)
        
        self.__encendido = False
        self.__esp32 = sc.Board("/dev/cu.usbserial-110")
        
        self.__esp32.pinMode(2, sc.OUTPUT)
        self.__esp32.pinMode(15, sc.INPUT)
        
        self.btn.clicked.connect(self.on_off_foquito)
        self.dial.valueChanged.connect(self.dial_cambiado)
        
        while True:
            val = self.__esp32.digitalRead(15)
            print(val)

    def dial_cambiado(self):
        valor = self.dial.value()
        self.__esp32.analogWrite(2, valor / 255.0)
        
    def on_off_foquito(self):
        self.__esp32.pinMode(2, sc.OUTPUT)
        self.__encendido = not self.__encendido
        self.__esp32.digitalWrite(2, self.__encendido)
        if self.__encendido:
            self.btn.setText("QUE NO ME APRIETES 🤬")
        else:
            self.btn.setText("No Apretar")
    
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
