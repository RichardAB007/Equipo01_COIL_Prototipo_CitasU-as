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


# CONSULTAR HORARIOS DE LAS MANICURISTAS
print("\n--- HORARIOS DE ATENCIÓN ---")

print(manicurista1.obtener_horario())
print()
print(manicurista2.obtener_horario())


# VALIDAR EL MOTIVO DE LA CITA NO CONFIRMADA
print("\n--- VALIDACIÓN DE CITA 2 ---")
print(cita2.validar_reserva(datetime(2026, 11, 26, 17, 30)))

# REPROGRAMAR UNA CITA
print("\n--- REPROGRAMANDO CITA 2 ---")

if cita2.reprogramar(datetime(2026, 11, 26, 15, 0)):
    print("Cita reprogramada correctamente.")
    print(cita2.mostrar_resumen())
else:
    print("No se pudo reprogramar la cita.")

# CANCELAR UNA CITA
print("\n--- CANCELANDO CITA 1 ---")
cita1.cancelar()
print("Estado de la cita 1:", cita1.obtener_estado())

# CONSULTAR LOS ESTADOS FINALES
print("\n--- ESTADO FINAL DE LAS RESERVAS ---")

print("Cita 1:", cita1.obtener_estado())
print("Cita 2:", cita2.obtener_estado())