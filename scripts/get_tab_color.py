import pyautogui
import pyperclip
import time
import json
from PIL import ImageGrab

CONFIG_PATH = r"C:\BIZAGI_AUTOMATION\config\config.json"

with open(CONFIG_PATH, "r", encoding="utf-8") as file:
    config = json.load(file)

TOTAL_DIAGRAMS = config["total_diagrams"]
TAB_Y = config["tab_y"]
TAB_START_X = config["tab_start_x"]
TAB_SPACING = config["tab_spacing"]
EXPORT_BUTTON_X = config["export_button_x"]
EXPORT_BUTTON_Y = config["export_button_y"]
WAIT_AFTER_EXPORT = config["wait_after_export"]

# Color RGB de tab ACTIVA en Bizagi (calibrar con get_tab_color.py)
ACTIVE_TAB_COLOR = (255, 255, 255)   # ajustar según tu pantalla
COLOR_TOLERANCE = 30

def color_matches(pixel, target, tolerance):
    return all(abs(pixel[c] - target[c]) <= tolerance for c in range(3))

def click_tab_and_verify(tab_x, tab_y, max_attempts=3):
    """Hace clic en la tab y verifica que quedó activa por color."""
    for attempt in range(max_attempts):
        pyautogui.click(tab_x, tab_y)
        time.sleep(0.8)
        
        # Leer color exactamente donde hiciste clic
        pixel = pyautogui.pixel(tab_x, tab_y)
        
        if color_matches(pixel, ACTIVE_TAB_COLOR, COLOR_TOLERANCE):
            return True
        
        # Si no coincide, puede estar levemente desplazado: probar ±5px
        for offset in [-5, 5, -10, 10]:
            pixel = pyautogui.pixel(tab_x + offset, tab_y)
            if color_matches(pixel, ACTIVE_TAB_COLOR, COLOR_TOLERANCE):
                pyautogui.click(tab_x + offset, tab_y)
                time.sleep(0.8)
                return True
    
    print(f"  ADVERTENCIA: no se confirmó activación de tab en x={tab_x}")
    return False

# ==========================================
# SCRIPT DE CALIBRACIÓN (ejecutar primero)
# ==========================================
def calibrate_tab_color():
    """Ejecutar esto una sola vez para capturar el color real de tab activa."""
    print("Mueve el mouse a la tab D1 ACTIVA y espera 3 segundos...")
    time.sleep(3)
    x, y = pyautogui.position()
    pixel = pyautogui.pixel(x, y)
    print(f"Color en ({x}, {y}): RGB{pixel}")
    print("Usa ese valor como ACTIVE_TAB_COLOR en el script principal.")

# ==========================================
# LOOP EXPORTACIÓN
# ==========================================

print("=" * 50)
print("EXPORTADOR SVG BIZAGI — con verificación de tab")
print("=" * 50)
print(f"Diagramas: {TOTAL_DIAGRAMS}")
print("Tienes 5 segundos para enfocar Bizagi...")
time.sleep(5)

for i in range(TOTAL_DIAGRAMS):
    number = str(i + 1).zfill(3)
    filename = f"{number}.svg"
    
    print(f"\n[{number}] Navegando a D{i+1}...")
    
    tab_x = TAB_START_X + (i * TAB_SPACING)
    confirmed = click_tab_and_verify(tab_x, TAB_Y)
    
    if not confirmed:
        print(f"  Continuando de todas formas (revisar log)")
    
    time.sleep(0.5)
    
    # Exportar
    pyautogui.click(EXPORT_BUTTON_X, EXPORT_BUTTON_Y)
    time.sleep(2)
    
    pyperclip.copy(filename)
    pyautogui.hotkey("ctrl", "a")
    pyautogui.hotkey("ctrl", "v")
    time.sleep(0.5)
    
    pyautogui.press("tab")
    time.sleep(0.3)
    
    pyautogui.press("home")
    pyautogui.press("down", presses=4)
    time.sleep(0.5)
    
    pyautogui.press("tab")
    time.sleep(0.3)
    pyautogui.press("enter")
    
    print(f"  OK -> {filename}")
    time.sleep(WAIT_AFTER_EXPORT)

print("\nEXPORTACIÓN COMPLETADA")