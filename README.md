# bizagi-svg-rpa

Herramienta de automatización RPA para exportar diagramas BPMN desde Bizagi Modeler y convertirlos a PNG con fondo blanco.

## ¿Qué hace?

Automatiza la exportación masiva de diagramas desde Bizagi Modeler 4.0 usando PyAutoGUI, y convierte los SVG exportados a PNG limpio con fondo blanco, sin intervención manual.

## Flujo de trabajo

```
Bizagi Modeler → exportar SVGs (automatizado) → convertir SVGs a PNG (automatizado)
```

## Estructura del proyecto

```
BIZAGI_AUTOMATION/
├── config/
│   └── config.json          # Coordenadas y parámetros configurables
├── scripts/
│   ├── export_svg.py         # Exporta diagramas desde Bizagi a SVG
│   ├── export_png.py         # Exporta diagramas desde Bizagi a PNG (alternativo)
│   ├── svg_a_png.py          # Convierte SVG a PNG con fondo blanco
│   ├── get_tab_color.py      # Utilidad para calibrar color de tabs
│   ├── run_export_svg.ps1    # Launcher SVG
│   ├── run_export_png.ps1    # Launcher PNG directo
│   └── run_svg_a_png.ps1     # Launcher conversión SVG a PNG
└── README.md
```

## Tecnologías

- Python 3.x
- PyAutoGUI
- Pyperclip
- CairoSVG
- PowerShell
- Git

## Configuración

Editar `config/config.json` con las coordenadas de tu pantalla:

```json
{
  "total_diagrams": 5,
  "tab_start_x": 000,
  "tab_spacing": 00,
  "tab_y": 000,
  "export_button_x": 000,
  "export_button_y": 000,
  "wait_after_export": 5
}
```

## Instalación

```powershell
pip install pyautogui pyperclip cairosvg
```

## Uso

**Exportar SVGs desde Bizagi:**
```powershell
.\scripts\run_export_svg.ps1
```

**Convertir SVGs a PNG con fondo blanco:**
```powershell
.\scripts\run_svg_a_png.ps1
```

## Contexto

Desarrollado para automatizar la documentación de procesos BPMN en entornos donde Bizagi Modeler es la herramienta estándar y se requiere exportar múltiples diagramas de forma repetitiva.

## Autor

Renato Urday — [github.com/urdayrenato](https://github.com/urdayrenato)
```