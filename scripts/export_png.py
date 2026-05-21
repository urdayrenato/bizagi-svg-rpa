import pyautogui
import pyperclip
import time
import json
import subprocess

# ==========================================
# CONFIG
# ==========================================

CONFIG_PATH = r"C:\BIZAGI_AUTOMATION\config\config.json"

with open(CONFIG_PATH, "r", encoding="utf-8") as file:
    config = json.load(file)

TOTAL_DIAGRAMS    = config["total_diagrams"]
TAB_START_X       = config["tab_start_x"]
TAB_SPACING       = config["tab_spacing"]
TAB_Y             = config["tab_y"]
EXPORT_BUTTON_X   = config["export_button_x"]
EXPORT_BUTTON_Y   = config["export_button_y"]

# ==========================================
# COLOR TAB ACTIVA
# ==========================================

ACTIVE_TAB_COLOR = (228, 228, 228)
COLOR_TOLERANCE  = 30

# ==========================================
# FUNCIONES
# ==========================================

def color_matches(pixel, target, tolerance):
    return all(abs(pixel[i] - target[i]) <= tolerance for i in range(3))


def wait_for_tab_active(tab_x, tab_y, timeout=15):
    """
    Espera hasta que el color de la tab confirme
    que Bizagi terminó de activarla.
    Devuelve True si lo confirma, False si agotó el timeout.
    """
    deadline = time.time() + timeout
    while time.time() < deadline:
        pixel = pyautogui.pixel(tab_x, tab_y)
        if color_matches(pixel, ACTIVE_TAB_COLOR, COLOR_TOLERANCE):
            return True
        time.sleep(0.4)
    return False


def wait_for_cursor_normal(timeout=20):
    """
    Espera hasta que el cursor deje de ser 'ocupado'.
    Bizagi pone cursor de espera mientras renderiza o exporta.
    """
    import ctypes

    class POINT(ctypes.Structure):
        _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]

    # WAIT cursor tiene ID = 3 en Windows
    WAIT_CURSOR_ID = 3

    deadline = time.time() + timeout
    while time.time() < deadline:
        cursor_info = ctypes.windll.user32.GetCursor()
        # Si el cursor ya no es el de espera, Bizagi terminó
        if cursor_info != WAIT_CURSOR_ID:
            return True
        time.sleep(0.3)
    return True  # si agotó timeout igual continuamos


def click_tab(tab_x, tab_y):
    """
    Hace clic en la tab y espera confirmación visual activa.
    Intenta pequeños offsets si el primer clic no confirma.
    """
    for offset in [0, -5, 5, -10, 10]:
        x = tab_x + offset
        pyautogui.click(x, tab_y)
        time.sleep(0.5)
        if wait_for_tab_active(x, tab_y, timeout=5):
            return True
    return False


def cerrar_visor_imagenes():
    """
    Cierra el visor de imágenes de Windows si se abrió.
    """
    subprocess.call(
        ["taskkill", "/F", "/IM", "Photos.exe"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    subprocess.call(
        ["taskkill", "/F", "/IM", "Microsoft.Photos.exe"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

# ==========================================
# INICIO
# ==========================================

print("=" * 50)
print("EXPORTADOR PNG BIZAGI")
print("=" * 50)
print(f"Diagramas: {TOTAL_DIAGRAMS}")
print("\nTienes 5 segundos para enfocar Bizagi...")
time.sleep(5)

# ==========================================
# LOOP EXPORTACIÓN
# ==========================================

for i in range(TOTAL_DIAGRAMS):

    number   = str(i + 1).zfill(3)
    filename = f"{number}.png"

    print(f"\n--- Diagrama {number} ---")

    # ======================================
    # CAMBIO DE TAB
    # ======================================

    tab_x   = TAB_START_X + (i * TAB_SPACING)
    success = click_tab(tab_x, TAB_Y)

    if success:
        print("Tab activada")
    else:
        print("Advertencia: tab no confirmada, continuando igual")

    # ======================================
    # ESPERAR QUE BIZAGI TERMINE DE RENDERIZAR
    # Detectamos cuando el cursor deja de ser "ocupado"
    # ======================================

    print("Esperando que Bizagi termine de renderizar...")
    wait_for_cursor_normal(timeout=20)

    # Pausa mínima de seguridad post-render
    time.sleep(1.5)

    # ======================================
    # EXPORTAR
    # ======================================

    pyautogui.moveTo(EXPORT_BUTTON_X, EXPORT_BUTTON_Y, duration=0.05)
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
    # GUARDAR
    # ======================================

    pyautogui.press("tab")
    time.sleep(0.3)
    pyautogui.press("enter")

    # ======================================
    # ESPERAR QUE BIZAGI TERMINE DE EXPORTAR
    # Mismo truco: cursor deja de ser ocupado
    # ======================================

    print("Esperando exportación PNG...")
    wait_for_cursor_normal(timeout=30)

    # Pausa mínima post-exportación
    time.sleep(1.5)

    # ======================================
    # CERRAR VISOR SI SE ABRIÓ
    # ======================================

    cerrar_visor_imagenes()

    print(f"OK -> {filename}")

# ==========================================
# FIN
# ==========================================

print("\nEXPORTACIÓN COMPLETADA")