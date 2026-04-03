from vpython import *
import serial
import time
import sys
from math import radians

# Imposta la porta seriale (modifica COM3 con la tua porta)
try:
    ser = serial.Serial('COM10', 115200, timeout=1)
    time.sleep(1)  # attesa per stabilizzare la connessione seriale
except:
    print("Failed to open serial port.")
    exit()

# Creazione della scena e del cubo
scene = canvas(title='Rotating Cube from Serial', width=800, height=600,
               center=vector(0,0,0), up = vector(0, 0, 1), forward = vector(0, -1, 0), background=color.black)

angle_x_abs = 0
angle_y_abs = 0
angle_z_abs = 0

cube = box(pos=vector(0,0,0), size=vector(2,2,2), color=color.gray(0.5), opacity=0.8)

# Asse X (rosso)
arrow(
    pos=vector(0,0,0),
    axis=vector(3,0,0),
    color=color.red,
    shaftwidth=0.05
)
# Asse Y (verde)
arrow(
    pos=vector(0,0,0),
    axis=vector(0,3,0),
    color=color.green,
    shaftwidth=0.05
)
# Asse Z (blu)
arrow(
    pos=vector(0,0,0),
    axis=vector(0,0,3),
    color=color.blue,
    shaftwidth=0.05
)

ser.reset_input_buffer()

while True:

    if ser.in_waiting > 0:
        line = ''
        try:
            line = ser.readline().decode('utf-8', errors='replace').strip()  # legge una linea
            
            try:
                x_str, y_str, z_str = line.split(',')
                if len(x_str) == 0 or len(y_str) == 0 or len(z_str) == 0:
                    ser.reset_input_buffer()
                    continue        
            except ValueError:
                # linea malformata
                continue

            try:
                angle_x = radians(float(x_str))
                angle_y = radians(float(y_str))
                angle_z = radians(float(z_str))
            except ValueError:
                # dati non numerici
                continue

            # Ruota il cubo attorno a ciascun asse
            cube.rotate(angle=angle_x - angle_x_abs, axis=vector(1,0,0), origin=cube.pos)
            cube.rotate(angle=angle_y - angle_y_abs, axis=vector(0,1,0), origin=cube.pos)
            # cube.rotate(angle=angle_z - angle_z_abs, axis=vector(0,0,1), origin=cube.pos)

            angle_x_abs = angle_x
            angle_y_abs = angle_y
            # angle_z_abs = angle_z
        except Exception as e:
            print(f"Error: {e}, Line: {repr(line)}")
            ser.reset_input_buffer()
