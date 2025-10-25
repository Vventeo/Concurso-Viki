import sys
import serial
import serial.tools.list_ports
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout, QMessageBox
)
from PyQt5.QtCore import Qt, QTimer, QPropertyAnimation, pyqtProperty
from PyQt5.QtGui import QColor, QPalette, QFont


class Fondo(QWidget):
    """Widget animable para cambiar el color de fondo"""
    def __init__(self):
        super().__init__()
        self._color = QColor("#2b2b2b")

    def getColor(self):
        return self._color

    def setColor(self, color):
        self._color = color
        pal = self.palette()
        pal.setColor(QPalette.Window, self._color)
        self.setPalette(pal)
        self.setAutoFillBackground(True)

    color = pyqtProperty(QColor, getColor, setColor)


class VentanaConcurso(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Concurso Viki")
        self.setGeometry(300, 200, 500, 300)

        # --- Fondo animado ---
        self.fondo = Fondo()
        self.layout = QVBoxLayout(self)
        self.layout.addWidget(self.fondo)
        self.fondo.setLayout(QVBoxLayout())

        # --- Texto principal ---
        self.label = QLabel("Esperando botón...", self)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("color: white;")
        self.label.setFont(QFont("Segoe UI", 24, QFont.Bold))
        self.fondo.layout().addWidget(self.label)

        # --- Animación de fondo ---
        self.animacion = QPropertyAnimation(self.fondo, b"color")
        self.animacion.setDuration(600)

        # --- Puerto serie ---
        self.arduino = self.conectar_arduino()
        self.timer = QTimer()
        self.timer.timeout.connect(self.leer_datos)
        if self.arduino:
            self.timer.start(200)
        else:
            self.label.setText("⚠️ Arduino no detectado")

        # Color inicial
        self.actualizar_color("#2b2b2b")

    def conectar_arduino(self):
        """Detecta y conecta automáticamente el puerto Arduino"""
        try:
            puertos = list(serial.tools.list_ports.comports())
            for p in puertos:
                if "Arduino" in p.description or "CH340" in p.description:
                    ser = serial.Serial(p.device, 9600, timeout=1)
                    return ser
            return None
        except Exception as e:
            print(f"Error al conectar Arduino: {e}")
            return None

    def leer_datos(self):
        """Lee los datos que envía el Arduino"""
        try:
            if self.arduino and self.arduino.in_waiting > 0:
                data = self.arduino.readline().decode().strip()
                if data == "1":
                    self.mostrar_ganador("Jugador 1", "#1e90ff")  # Azul
                elif data == "2":
                    self.mostrar_ganador("Jugador 2", "#ff6347")  # Rojo
                elif data == "0":
                    self.mostrar_espera()
        except Exception as e:
            print("Error leyendo datos:", e)

    def mostrar_ganador(self, jugador, color):
        self.label.setText(f"🏆 {jugador} gana!")
        self.label.setStyleSheet("color: white;")
        self.actualizar_color(color)

    def mostrar_espera(self):
        self.label.setText("Esperando botón...")
        self.label.setStyleSheet("color: white;")
        self.actualizar_color("#2b2b2b")

    def actualizar_color(self, color_str):
        """Cambia el color de fondo con animación"""
        color = QColor(color_str)
        self.animacion.stop()
        self.animacion.setStartValue(self.fondo.getColor())
        self.animacion.setEndValue(color)
        self.animacion.start()


def main():
    app = QApplication(sys.argv)
    ventana = VentanaConcurso()
    ventana.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
