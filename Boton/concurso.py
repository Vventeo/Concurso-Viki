import sys
import serial
import time
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QColor, QPalette

# --- CONFIGURAR EL PUERTO SERIAL ---
# Cambia "COM4" por el puerto de tu Arduino
time.sleep(2)
arduino = serial.Serial('COM4', 9600, timeout=1)

class VentanaConcurso(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Concurso - Preguntas y Respuestas")
        self.resize(500, 300)

        self.label = QLabel("Esperando jugador...", self)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setFont(QFont("Arial", 26))

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        self.setLayout(layout)

        self.actualizar_color("gray")

        # Leer datos cada 100 ms
        self.timer = QTimer()
        self.timer.timeout.connect(self.leer_datos)
        self.timer.start(100)

    def leer_datos(self):
        if arduino.in_waiting > 0:
            dato = arduino.readline().decode('utf-8').strip()
            
            if dato == "0":
                self.label.setText("esperando...")
                self.actualizar_color("gray")

            elif dato == "1":
                self.label.setText("el gei numero 2 gano")
                self.actualizar_color("red")

            elif dato == "2":
                self.label.setText("el gei numero 1 gano")
                self.actualizar_color("blue")

    def actualizar_color(self, color):
        paleta = self.palette()
        paleta.setColor(QPalette.Window, QColor(color))
        self.setPalette(paleta)
        self.setAutoFillBackground(True)

def main():
    app = QApplication(sys.argv)
    ventana = VentanaConcurso()
    ventana.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
