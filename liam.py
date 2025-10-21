import serial
import time

arduino = serial.Serial(port='COM8', baudrate=9600, timeout=1)
time.sleep(2)

print("Type 1–5 for LED patterns, 'off' to turn off, or 'exit' to quit.")

while True:
    command = input("Enter command: ").strip().lower()

    if command == "exit":
        print("Exiting program...")
        break
    elif command in ["1", "2", "3", "4", "5", "off"]:
        arduino.write((command + "\n").encode())
        time.sleep(0.5)
    else:
        print("Invalid command. Use 1–5, off, or exit.")
