import cv2
import datetime
import time
from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton, QHBoxLayout, QMessageBox
from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtCore import QTimer, QThread
from logic.esp32_comm import send_to_esp32

class MoveThread(QThread):
    def run(self):
        for _ in range(3):  # Repeat pattern 3 times
            send_to_esp32("servo_1_open\n")
            send_to_esp32("servo_2_close\n")
            time.sleep(0.5)
            send_to_esp32("servo_1_close\n")
            send_to_esp32("servo_2_open\n")
            time.sleep(0.5)
        send_to_esp32("servo_1_close\n")
        send_to_esp32("servo_2_close\n")

class CameraScreen(QWidget):
    def __init__(self):
        super().__init__()

        # Title label
        self.title_label = QLabel("<h2 style='color:#007acc;'>Servo Motor Control Interface</h2>")
        self.info_label = QLabel("Use buttons below to control servo motors via ESP32 and see live camera feed.")

        # Camera preview label
        self.label = QLabel()
        self.label.setStyleSheet("border: 2px solid #007acc; background-color: #f0f0f0;")
        self.label.setFixedHeight(320)

        # Buttons
        self.btn_s1_open = QPushButton("Open Servo 1")
        self.btn_s2_open = QPushButton("Open Servo 2")
        self.btn_both_open = QPushButton("Open Both Servos")
        self.btn_both_close = QPushButton("Close Both Servos")
        self.btn_start_camera = QPushButton("Start Camera")
        self.btn_stop_camera = QPushButton("Stop Camera")
        self.btn_robot_motion = QPushButton("🤖 Move Like Robot")

        # Apply button styles
        for btn in [self.btn_s1_open, self.btn_s2_open, self.btn_both_open, self.btn_both_close,
                    self.btn_start_camera, self.btn_stop_camera, self.btn_robot_motion]:
            btn.setStyleSheet("padding: 10px; font-weight: bold; background-color: #007acc; color: white; border-radius: 6px;")

        self.btn_robot_motion.setStyleSheet("padding: 10px; font-weight: bold; background-color: #ff9900; color: white; border-radius: 6px;")

        # Layouts
        layout = QVBoxLayout()
        layout.addWidget(self.title_label)
        layout.addWidget(self.info_label)
        layout.addWidget(self.label)

        control_row = QHBoxLayout()
        control_row.addWidget(self.btn_s1_open)
        control_row.addWidget(self.btn_s2_open)
        control_row.addWidget(self.btn_both_open)
        control_row.addWidget(self.btn_both_close)
        layout.addLayout(control_row)

        cam_row = QHBoxLayout()
        cam_row.addWidget(self.btn_start_camera)
        cam_row.addWidget(self.btn_stop_camera)
        layout.addLayout(cam_row)

        layout.addWidget(self.btn_robot_motion)

        self.setLayout(layout)
        self.setStyleSheet("background-color: #ffffff; font-family: Segoe UI;")

        # Connections
        self.btn_s1_open.clicked.connect(lambda: self.send_command("servo_1_open"))
        self.btn_s2_open.clicked.connect(lambda: self.send_command("servo_2_open"))
        self.btn_both_open.clicked.connect(self.open_both)
        self.btn_both_close.clicked.connect(self.close_both)
        self.btn_start_camera.clicked.connect(self.start_camera)
        self.btn_stop_camera.clicked.connect(self.stop_camera)
        self.btn_robot_motion.clicked.connect(self.move_like_robot)

        self.cap = None
        self.timer = QTimer()
        self.timer.timeout.connect(self.process_frame)

    def send_command(self, command):
        response = send_to_esp32(command + "\n")
        self.log_action(command, response)

    def open_both(self):
        self.send_command("servo_1_open")
        self.send_command("servo_2_open")

    def close_both(self):
        self.send_command("servo_1_close")
        self.send_command("servo_2_close")

    def move_like_robot(self):
        self.log_action("robot_motion", "Initiated robotic movement")
        self.move_thread = MoveThread()
        self.move_thread.start()

    def log_action(self, command, response):
        now = datetime.datetime.now().strftime("%H:%M:%S")
        with open("logs/log.txt", "a", encoding="utf-8") as f:
            f.write(f"[{now}] Command: {command} -> {response}\n")

    def start_camera(self):
        for index in range(3):
            cap = cv2.VideoCapture(index)
            if cap.isOpened():
                self.cap = cap
                self.timer.start(30)
                print(f"[INFO] Camera opened at index {index}.")
                return
            cap.release()

        self.label.setText("❌ Could not access camera.")
        print("[ERROR] No working camera found.")

    def stop_camera(self):
        if self.cap:
            self.timer.stop()
            self.cap.release()
            self.cap = None
            self.label.clear()
            QMessageBox.information(self, "Camera", "Camera stopped successfully.")
            print("[INFO] Camera stopped.")

    def process_frame(self):
        if self.cap is None:
            return

        ret, frame = self.cap.read()
        if not ret:
            self.label.setText("❌ Failed to read frame.")
            return

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w, ch = frame.shape
        bytes_per_line = ch * w
        qimg = QImage(frame.data, w, h, bytes_per_line, QImage.Format_RGB888)
        self.label.setPixmap(QPixmap.fromImage(qimg))