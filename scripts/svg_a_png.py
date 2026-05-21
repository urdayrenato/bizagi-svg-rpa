import cairosvg
import os

SVG_FOLDER = r'C:\BIZAGI_AUTOMATION\exportaciones\svg'
PNG_FOLDER = r'C:\BIZAGI_AUTOMATION\exportaciones\png'

os.makedirs(PNG_FOLDER, exist_ok=True)

for archivo in sorted(os.listdir(SVG_FOLDER)):
    if archivo.endswith('.svg'):
        nombre = archivo.replace('.svg', '.png')
        entrada = os.path.join(SVG_FOLDER, archivo)
        salida  = os.path.join(PNG_FOLDER, nombre)
        cairosvg.svg2png(url=entrada, write_to=salida, background_color='white')
        print('OK -> ' + nombre)

print('CONVERSION COMPLETADA')
