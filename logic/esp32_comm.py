import serial

def send_to_esp32(data):
    try:
        print(f"[DEBUG] Sending to ESP32: {data.strip()}")
        ser = serial.Serial("COM4", 9600, timeout=2)  # Change COM port if needed
        ser.write(data.encode())
        response = ser.readline().decode().strip()
        ser.close()
        print(f"[DEBUG] Response from ESP32: {response}")
        return response or "No response"
    except Exception as e:
        print(f"[ERROR] {e}")
        return f"[ERROR] {e}"
