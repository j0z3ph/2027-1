from PySide6.QtWidgets import QMainWindow 
from PySide6 import QtWidgets
from PySide6.QtCore import QThread, Signal
from ventana_ui import Ui_MainWindow
import sys
import simplecontroller as sc

class LecturaSerialThread(QThread):
    botonpresionado = Signal(bool)
    valoranalogico = Signal(float)
    
    def __init__(self, parent, esp32: sc.Board):
        super().__init__(parent)
        self.__esp32 = esp32
        self.__esp32.pinMode(15, sc.INPUT_PULLUP)
        self.__esp32.pinMode(13, sc.INPUT)
        self.__running = True
        
    def run(self):
        valor = True # no presionado
        while self.__running:
            if valor != self.__esp32.digitalRead(15):
                valor = not valor
                self.botonpresionado.emit(not valor)
            self.valoranalogico.emit(self.__esp32.analogRead(13))

    def stop(self):
        self.__running = False
        self.wait()
        

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        QMainWindow.__init__(self, *args, **kwargs)
        self.setupUi(self)
        
        self.__esp32 = sc.Board("/dev/cu.usbserial-110")
        self.__esp32.pinMode(2, sc.OUTPUT)
        self.__picado = False
        
        self.__hilo = LecturaSerialThread(self, self.__esp32)
        self.__hilo.botonpresionado.connect(self.lee_digital)
        self.__hilo.valoranalogico.connect(self.lee_analogico)
        self.__hilo.start()
        
        self.btn.clicked.connect(self.picado)
        self.dial.valueChanged.connect(self.manda_analogico)
        
    def lee_analogico(self, valor: float):
        self.analog.setValue(int(valor * 100))    
        
    def lee_digital(self, valor: bool):
        self.led.setChecked(valor)
        
    def manda_analogico(self):
        valor = self.dial.value()
        self.__esp32.analogWrite(2, valor / 255.0)
    
    def picado(self):
        self.__esp32.pinMode(2, sc.OUTPUT)
        self.__picado = not self.__picado
        self.__esp32.digitalWrite(2, self.__picado)
    
    def closeEvent(self, event):
        self.__hilo.stop()
        return super().closeEvent(event)    
        
    
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
