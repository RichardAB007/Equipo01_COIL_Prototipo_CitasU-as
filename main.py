from datetime import datetime, time
from cliente import Cliente
from manicurista import Manicurista
from servicio import Servicio
from reserva import Reserva

cliente1 = Cliente(1, "Laura", "Gómez", "3001234567", "laura@correo.com")
cliente2 = Cliente(2, "Sofía", "Martínez", "3109876543", "sofia@correo.com")

manicurista1 = Manicurista(1, "Camila", "Pérez", "Acrílicas", time(8, 0), time(17, 0))
manicurista2 = Manicurista(2, "Valentina", "Ríos", "Semipermanente", time(9, 0), time(18, 0))

servicio1 = Servicio(101, "Uñas Acrílicas Esculpidas", "Limado, extensión en acrílico y esmaltado", 85000.0, 90)
servicio2 = Servicio(102, "Manicura Semipermanente", "Limpieza de cutícula y esmaltado en gel", 45000.0, 60)

cita1 = Reserva(501, datetime(2026, 11, 26, 10, 0), cliente1, manicurista1, servicio1)
cita2 = Reserva(502, datetime(2026, 11, 26, 17, 30), cliente2, manicurista2, servicio2)

print("--- PROCESANDO CITA 1 ---")
if cita1.confirmar():
    print(cita1.mostrar_resumen())
else:
    print("No se pudo agendar la cita 1: fuera de horario o no disponible.")

print("\n--- PROCESANDO CITA 2 ---")
if cita2.confirmar():
    print(cita2.mostrar_resumen())
else:
    print("No se pudo agendar la cita 2: fuera de horario o no disponible.")
