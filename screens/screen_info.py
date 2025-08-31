from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout

class InfoScreen(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("<h2>ESP32 Servo Control Interface</h2>"))
        layout.addWidget(QLabel("Use buttons to control servos connected to your ESP32."))
        layout.addWidget(QLabel("Log screen tracks actions."))
        self.setLayout(layout)
