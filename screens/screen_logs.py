from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTextEdit, QPushButton
import os

class LogScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.textbox = QTextEdit()
        self.textbox.setReadOnly(True)

        self.refresh_btn = QPushButton("Refresh Logs")
        self.refresh_btn.clicked.connect(self.load_logs)

        layout = QVBoxLayout()
        layout.addWidget(self.textbox)
        layout.addWidget(self.refresh_btn)
        self.setLayout(layout)

        self.load_logs()

    def load_logs(self):
        if not os.path.exists("logs/log.txt"):
            self.textbox.setPlainText("No logs yet.")
            return

        with open("logs/log.txt", "r", encoding="utf-8") as f:
            self.textbox.setPlainText(f.read())
