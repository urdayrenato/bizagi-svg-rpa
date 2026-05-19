import pyautogui
import time

print("Pon el mouse sobre una TAB ACTIVA")
print("Tienes 5 segundos...")

time.sleep(5)

x, y = pyautogui.position()

pixel = pyautogui.pixel(x, y)

print(f"\nPosición: ({x}, {y})")
print(f"Color RGB: {pixel}")