from PySide6.QtWidgets import QMainWindow
from PySide6.QtCore import QThread, Signal, QEvent
from PySide6.QtGui import QPixmap, QImage
from PySide6 import QtWidgets
from video_ui import Ui_MainWindow
import cv2
import numpy as np
import sys

class VideoThread(QThread):
    nuevo_frame = Signal(np.ndarray)
    
    def __init__(self, /, parent = ...):
        super().__init__(parent)
        self.hilo_corriendo = True

    
    def run(self):
        video = cv2.VideoCapture(0)
        if video.isOpened():
            while self.hilo_corriendo:
                ret, frame = video.read()
                if ret:
                    self.nuevo_frame.emit(frame)
            video.release()
            
    def stop(self):
        self.hilo_corriendo = False
        self.wait()


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        QMainWindow.__init__(self, *args, **kwargs)
        self.setupUi(self)
        self.video_hilo = VideoThread(self)
        self.video_hilo.nuevo_frame.connect(self.nuevo_frame)        
        self.video_hilo.start()
        
    def nuevo_frame(self, frame):
        self.label.setPixmap(self.convert_cv_qt(frame))
        
    def convert_cv_qt(self, cv_img):
        """Convert from an opencv image to QPixmap"""
        rgb_image = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb_image.shape
        bytes_per_line = ch * w
        converted_image = QImage(rgb_image.data, w, h, bytes_per_line, QImage.Format.Format_RGB888)
        return QPixmap.fromImage(converted_image)
    
    def closeEvent(self, event: QEvent):
        self.video_hilo.stop()
        event.accept()
    
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
