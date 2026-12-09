from PySide6.QtWidgets import QMainWindow 
from PySide6 import QtWidgets
from PySide6.QtCore import QThread, Signal
from untitled_ui import Ui_MainWindow
import sys
import simplecontroller as sc

class LecturaDispoThread(QThread):
    btnpushado = Signal(bool)
    analogread = Signal(float)
    
    def __init__(self, parent, esp32: sc.Board):
        super().__init__(parent)
        self.__running = True
        self.__esp32 = esp32
        self.__esp32.pinMode(15, sc.INPUT_PULLUP)
        self.__esp32.pinMode(13, sc.INPUT)
    
    def run(self):
        var = True
        while self.__running:
            if var != self.__esp32.digitalRead(15):
                var = not var
                self.btnpushado.emit(not var)
            self.analogread.emit(self.__esp32.analogRead(13))
    
    def stop(self):
        self.__running = False
        self.wait()


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        QMainWindow.__init__(self, *args, **kwargs)
        self.setupUi(self)
        
        self.__encendido = False
        self.__esp32 = sc.Board("/dev/cu.usbserial-110")
        
        self.__esp32.pinMode(2, sc.OUTPUT)
        
        self.__hilo = LecturaDispoThread(self, self.__esp32)
        self.__hilo.btnpushado.connect(self.lectura_digital)
        self.__hilo.analogread.connect(self.lectura_analogica)
        
        self.__hilo.start()
        
        self.btn.clicked.connect(self.on_off_foquito)
        self.dial.valueChanged.connect(self.dial_cambiado)
        
        
        self.led.setEnabled(True)
    
    def lectura_analogica(self, val: float):
        self.analog.setValue(int(val * 100))
        
    def lectura_digital(self, val: bool):
        self.led.setChecked(val)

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
            
    def closeEvent(self, event):
        self.__hilo.stop()
        return super().closeEvent(event)
    
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
