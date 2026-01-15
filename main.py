import time
import random
import board
import busio
import tkinter as tk
from adafruit_ahtx0 import AHTx0
import adafruit_ssd1306
from PIL import Image, ImageDraw, ImageFont
from bmp180 import BMP180

# ----------------------------
# CONFIGURACIÓN DE GOOGLE SHEETS
# ----------------------------

import gspread
from oauth2client.service_account import ServiceAccountCredentials

# Autenticación con Google Sheets
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
credentials = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(credentials)
sheet = client.open("Datos_Weather_Station").sheet1  # o .worksheet("Registro")

# ----------------------------
# CONFIGURACIÓN DE HARDWARE
# ----------------------------

i2c = busio.I2C(board.SCL, board.SDA)
disp = adafruit_ssd1306.SSD1306_I2C(128, 64, i2c, addr=0x3C)
disp.fill(0)
disp.show()

aht20 = AHTx0(i2c)
bmp180 = BMP180(i2c)
bmp180.sea_level_pressure = 1013.25

# ----------------------------
# INTERFAZ GRÁFICA (800x600)
# ----------------------------

root = tk.Tk()
root.title("Monitor Ambiental - Universidad ECCI")
root.geometry("800x600")
root.configure(bg="#e6f2ff")  # Fondo azul claro

# Fuente uniforme
FONT_TITLE = ("Arial", 24, "bold")
FONT_DATA = ("Arial", 20)

# Título centrado
title_label = tk.Label(root, text="Universidad ECCI - Weather Station", font=FONT_TITLE,
                       bg="#e6f2ff", fg="#003366")
title_label.pack(pady=20)

# Variables y etiquetas de medición
temp_var = tk.StringVar()
hum_var = tk.StringVar()
pres_var = tk.StringVar()

temp_label = tk.Label(root, textvariable=temp_var, font=FONT_DATA, bg="#e6f2ff", fg="#000000")
temp_label.pack(pady=10)

hum_label = tk.Label(root, textvariable=hum_var, font=FONT_DATA, bg="#e6f2ff", fg="#000000")
hum_label.pack(pady=10)

pres_label = tk.Label(root, textvariable=pres_var, font=FONT_DATA, bg="#e6f2ff", fg="#000000")
pres_label.pack(pady=10)

# OLED setup
width = disp.width
height = disp.height
image = Image.new("1", (width, height))
draw = ImageDraw.Draw(image)
font = ImageFont.load_default()

# ----------------------------
# FUNCIONES
# ----------------------------

def update_data():
    try:
        temp = aht20.temperature
        hum = aht20.relative_humidity
        pres = bmp180.pressure

        temp_var.set(f"Temperatura: {temp:.1f} °C")
        hum_var.set(f"Humedad: {hum:.1f} %")
        pres_var.set(f"Presión: {pres:.1f} hPa")

        with open("datos_ambientales.txt", "a") as file:
            file.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')}, Temp: {temp:.1f}, Hum: {hum:.1f}, Pres: {pres:.1f}\n")
        
        # Guardar en Google Sheets
        fecha = time.strftime('%Y-%m-%d %H:%M:%S')
        fila = [fecha, f"{temp:.1f}", f"{hum:.1f}", f"{pres:.1f}"]
        sheet.append_row(fila)

        # Actualiza OLED
        draw.rectangle((0, 0, width, height), outline=0, fill=0)
        draw.text((0, 0), "Universidad ECCI", font=font, fill=255)
        draw.text((0, 16), f"Temp: {temp:.1f} C", font=font, fill=255)
        draw.text((0, 32), f"Hum: {hum:.1f} %", font=font, fill=255)
        draw.text((0, 48), f"Pres: {pres:.1f} hPa", font=font, fill=255)
        disp.image(image)
        disp.show()

    except Exception as e:
        temp_var.set("Error de temperatura")
        hum_var.set("Error de humedad")
        pres_var.set("Error de presión")
        print("Error:", e)

    root.after(2000, update_data)

# ----------------------------
# BOTONES
# ----------------------------

tk.Button(root, text="Iniciar Monitorización", font=FONT_DATA, command=update_data,
          bg="#3399ff", fg="white").pack(pady=20)

tk.Button(root, text="Cerrar", font=FONT_DATA, command=root.destroy,
          bg="#ff4d4d", fg="white").pack(pady=10)

# ----------------------------
# INICIO DE LA INTERFAZ
# ----------------------------

root.mainloop()