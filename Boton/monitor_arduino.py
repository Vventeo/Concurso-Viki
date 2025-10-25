import sys
import serial
import threading
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QColor, QPalette

# Cambia COM3 por el puerto correcto en tu PC
# En Linux o macOS suele ser /dev/ttyUSB0 o /dev/ttyACM0
arduino = serial.Serial('COM4', 9600, timeout=1)

class VentanaArduino(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Monitor Arduino con PyQt5")
        self.resize(400, 300)

        # Etiqueta de estado
        self.label = QLabel("Esperando datos...", self)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setFont(QFont("Arial", 22))

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        self.setLayout(layout)

        # Colores iniciales
        self.actualizar_color("gray")

        # Temporizador para leer datos cada 100ms
        self.timer = QTimer()
        self.timer.timeout.connect(self.leer_datos)
        self.timer.start(100)

    def leer_datos(self):
        if arduino.in_waiting > 0:
            dato = arduino.readline().decode('utf-8').strip()
            if dato == "1":
                self.label.setText("Jugador 1")
                self.actualizar_color("red")
            elif dato == "2":
                self.label.setText("Jugador 2")
                self.actualizar_color("green")
            elif dato == "0":
                self.label.setText("Esperando...")
                self.actualizar_color("gray")

    def actualizar_color(self, color):
        paleta = self.palette()
        paleta.setColor(QPalette.Window, QColor(color))
        self.setPalette(paleta)
        self.setAutoFillBackground(True)

def main():
    app = QApplication(sys.argv)
    ventana = VentanaArduino()
    ventana.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
