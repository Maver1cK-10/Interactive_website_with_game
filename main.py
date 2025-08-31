from PyQt5.QtWidgets import QApplication, QMainWindow, QStackedWidget, QPushButton, QVBoxLayout, QWidget
from screens.screen_info import InfoScreen
from screens.screen_camera import CameraScreen
from screens.screen_logs import LogScreen

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ESP32 ArUco Control GUI")
        self.resize(800, 600)

        self.stack = QStackedWidget()
        self.stack.addWidget(InfoScreen())
        self.stack.addWidget(CameraScreen())
        self.stack.addWidget(LogScreen())

        btn_info = QPushButton("Info")
        btn_camera = QPushButton("Camera + Control")
        btn_logs = QPushButton("Logs")

        btn_info.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        btn_camera.clicked.connect(lambda: self.stack.setCurrentIndex(1))
        btn_logs.clicked.connect(lambda: self.stack.setCurrentIndex(2))

        layout = QVBoxLayout()
        layout.addWidget(btn_info)
        layout.addWidget(btn_camera)
        layout.addWidget(btn_logs)
        layout.addWidget(self.stack)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

if __name__ == "__main__":
    import sys
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
