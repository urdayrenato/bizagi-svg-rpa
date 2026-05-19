import pyautogui
import pyperclip
import time
import json

# ==========================================
# CONFIG
# ==========================================

CONFIG_PATH = r"C:\BIZAGI_AUTOMATION\config\config.json"

with open(CONFIG_PATH, "r", encoding="utf-8") as file:
    config = json.load(file)

TOTAL_DIAGRAMS = config["total_diagrams"]

TAB_START_X = config["tab_start_x"]
TAB_SPACING = config["tab_spacing"]
TAB_Y = config["tab_y"]

EXPORT_BUTTON_X = config["export_button_x"]
EXPORT_BUTTON_Y = config["export_button_y"]

WAIT_AFTER_EXPORT = config["wait_after_export"]

# ==========================================
# COLOR TAB ACTIVA
# ==========================================

ACTIVE_TAB_COLOR = (228, 228, 228)

COLOR_TOLERANCE = 30

# ==========================================
# FUNCIONES
# ==========================================

def color_matches(pixel, target, tolerance):

    return all(
        abs(pixel[i] - target[i]) <= tolerance
        for i in range(3)
    )

def click_tab_and_verify(tab_x, tab_y):

    pyautogui.click(tab_x, tab_y)

    time.sleep(1)

    pixel = pyautogui.pixel(tab_x, tab_y)

    if color_matches(pixel, ACTIVE_TAB_COLOR, COLOR_TOLERANCE):
        return True

    # pequeños ajustes automáticos
    for offset in [-5, 5, -10, 10]:

        test_x = tab_x + offset

        pixel = pyautogui.pixel(test_x, tab_y)

        if color_matches(pixel, ACTIVE_TAB_COLOR, COLOR_TOLERANCE):

            pyautogui.click(test_x, tab_y)

            time.sleep(1)

            return True

    return False

# ==========================================
# INICIO
# ==========================================

print("=" * 50)
print("EXPORTADOR SVG BIZAGI")
print("=" * 50)

print(f"Diagramas: {TOTAL_DIAGRAMS}")

print("\nTienes 5 segundos para enfocar Bizagi...")
time.sleep(5)

# ==========================================
# LOOP EXPORTACIÓN
# ==========================================

for i in range(TOTAL_DIAGRAMS):

    number = str(i + 1).zfill(3)

    filename = f"{number}.svg"

    print(f"\nExportando {filename}")

    # ======================================
    # TAB
    # ======================================

    tab_x = TAB_START_X + (i * TAB_SPACING)

    success = click_tab_and_verify(tab_x, TAB_Y)

    if success:
        print("Tab activada correctamente")
    else:
        print("Advertencia: tab no confirmada")

    time.sleep(0.5)

    # ======================================
    # EXPORTAR
    # ======================================

    pyautogui.moveTo(
        EXPORT_BUTTON_X,
        EXPORT_BUTTON_Y,
        duration=0.05
    )

    pyautogui.click()

    time.sleep(2)

    # ======================================
    # NOMBRE ARCHIVO
    # ======================================

    pyperclip.copy(filename)

    pyautogui.hotkey("ctrl", "a")

    pyautogui.hotkey("ctrl", "v")

    time.sleep(0.5)

    # ======================================
    # TIPO SVG
    # ======================================

    pyautogui.press("tab")

    time.sleep(0.3)

    pyautogui.press("home")

    pyautogui.press("down", presses=4)

    time.sleep(0.5)

    # ======================================
    # BOTÓN GUARDAR
    # ======================================

    pyautogui.press("tab")

    time.sleep(0.3)

    pyautogui.press("enter")

    print(f"OK -> {filename}")

    time.sleep(WAIT_AFTER_EXPORT)

# ==========================================
# FIN
# ==========================================

print("\nEXPORTACIÓN COMPLETADA")